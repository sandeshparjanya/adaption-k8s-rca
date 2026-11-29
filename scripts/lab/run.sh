#!/usr/bin/env bash
# Usage: scripts/lab/run.sh [--repeats N] [--category X] [--out DIR] [--exam]
#   Applies every scenario (scenarios/<category>/<variant>.yaml) N times in a fresh random
#   namespace, waits for the failure, captures the bundle, deletes the namespace.
#   Default: train variants -> data/lab_raw/.  --exam: ONLY exam_* variants -> must be under eval/ (e.g. eval/raw).
#   Env: VARIANTS="v1 v2" (only these variants), KUBE_CONTEXT (default kind-rca-lab), WAIT_TIMEOUT seconds (default 150).
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$HERE/../.." && pwd)
CTX=${KUBE_CONTEXT:-kind-rca-lab}; export KUBE_CONTEXT=$CTX
TIMEOUT=${WAIT_TIMEOUT:-150}
REPEATS=1; CAT=""; OUT=""; EXAM=0
while [[ $# -gt 0 ]]; do
  case $1 in
    --repeats) REPEATS=$2; shift 2;;
    --category) CAT=$2; shift 2;;
    --out) OUT=$2; shift 2;;
    --exam) EXAM=1; shift;;
    *) echo "unknown arg $1" >&2; exit 2;;
  esac
done
if [[ -z $OUT ]]; then if (( EXAM )); then OUT=$ROOT/eval/raw; else OUT=$ROOT/data/lab_raw; fi; fi
if (( EXAM )) && [[ $OUT != *eval* ]]; then echo "--exam output must be under eval/" >&2; exit 2; fi
if (( ! EXAM )) && [[ $OUT == *eval* ]]; then echo "train output must not be under eval/" >&2; exit 2; fi
K() { kubectl --context "$CTX" "$@"; }
K get nodes >/dev/null || { echo "cluster not reachable; run scripts/lab/setup.sh" >&2; exit 1; }
mkdir -p "$OUT"

PODS=(api worker billing-svc frontend etl-job checkout-api search-indexer notifier auth-proxy report-gen ingest-worker cart-svc)
NSS=(payments web data-platform staging team-a analytics shop platform)
hex() { od -An -N8 -tx1 /dev/urandom | tr -d ' \n' | cut -c1-"$1"; }
pick() { local a=("$@"); echo "${a[RANDOM % ${#a[@]}]}"; }

# regex (ERE) over the signal string that says "the failure has manifested"
rx_for() {
  case $1 in
    image_not_found|image_pull_auth) echo 'ImagePullBackOff|ErrImagePull';;
    oom_killed) echo 'OOMKilled +R[1-9]';;
    app_crash_startup|dependency_unreachable|init_container_failure) echo 'CrashLoopBackOff';;
    permission_denied) echo 'CrashLoopBackOff|CreateContainerConfigError';;
    bad_command) echo 'CrashLoopBackOff|RunContainerError|StartError|CreateContainerError';;
    missing_config_ref) echo 'CreateContainerConfigError';;
    liveness_probe_failure) echo 'R[2-9].*EVENTS:.*Unhealthy';;
    readiness_probe_failure) echo '^Running.*EVENTS:.*Unhealthy';;
    insufficient_resources|scheduling_constraints) echo '^Pending.*EVENTS:.*FailedScheduling';;
    volume_mount_failure) echo 'EVENTS:.*(FailedMount|FailedScheduling)';;
    ephemeral_storage_eviction) echo '^Failed Evicted';;
    *) echo "no wait rule for $1" >&2; return 1;;
  esac
}
settle_for() { case $1 in readiness_probe_failure|liveness_probe_failure) echo 15;; *) echo 5;; esac; }
signal() { # <ns> <pod>
  local s e
  s=$(K get pod "$2" -n "$1" -o jsonpath='{.status.phase} {.status.reason}{range .status.initContainerStatuses[*]} [{.state.waiting.reason} {.state.terminated.reason} {.lastState.terminated.reason} R{.restartCount}]{end}{range .status.containerStatuses[*]} [{.state.waiting.reason} {.state.terminated.reason} {.lastState.terminated.reason} R{.restartCount}]{end}' 2>/dev/null || true)
  e=$(K get events -n "$1" --field-selector "involvedObject.name=$2" -o jsonpath='{.items[*].reason}' 2>/dev/null || true)
  echo "$s EVENTS: $e"
}

n_ok=0; n_fail=0
for f in "$HERE"/scenarios/*/*.yaml; do
  category=$(basename "$(dirname "$f")"); variant=$(basename "$f" .yaml)
  [[ -z $CAT || $CAT == "$category" ]] || continue
  [[ -z ${VARIANTS:-} || " $VARIANTS " == *" $variant "* ]] || continue
  if (( EXAM )); then [[ $variant == exam_* ]] || continue; else [[ $variant != exam_* ]] || continue; fi
  rx=$(rx_for "$category")
  mkdir -p "$OUT/$category"
  for ((i = 1; i <= REPEATS; i++)); do
    ns="$(pick "${NSS[@]}")-$(hex 5)"
    pod="$(pick "${PODS[@]}")-$(hex 9)-$(hex 5)"
    echo "[$category/$variant #$i] ns=$ns pod=$pod"
    K create namespace "$ns" >/dev/null
    if sed "s/__NAME__/$pod/g; s/__NS__/$ns/g" "$f" | K apply -n "$ns" -f - >/dev/null; then
      ok=0; deadline=$((SECONDS + TIMEOUT))
      while (( SECONDS < deadline )); do
        if [[ $(signal "$ns" "$pod") =~ $rx ]]; then ok=1; break; fi
        sleep 3
      done
      if (( ok )); then
        sleep "$(settle_for "$category")"
        rel="$category/$variant-$i.txt"
        "$HERE/capture.sh" "$ns" "$pod" > "$OUT/$rel.tmp" && mv "$OUT/$rel.tmp" "$OUT/$rel"
        printf '{"file":"%s","category":"%s","variant":"%s"}\n' "$rel" "$category" "$variant" >> "$OUT/labels.jsonl"
        n_ok=$((n_ok + 1))
      else
        echo "  WARN: failure did not manifest within ${TIMEOUT}s, skipped; last signal: $(signal "$ns" "$pod")" >&2
        n_fail=$((n_fail + 1))
      fi
    else
      echo "  WARN: apply failed, skipped" >&2; n_fail=$((n_fail + 1))
    fi
    K delete namespace "$ns" --wait=false >/dev/null || true
  done
done
echo "done: $n_ok captured, $n_fail skipped -> $OUT"
