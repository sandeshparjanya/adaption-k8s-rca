#!/usr/bin/env bash
# Usage: scripts/lab/capture.sh <namespace> <pod>   -> prints the diagnostic bundle on stdout.
# Format: ### POD / ### EVENTS / ### LOGS (see docs/SCOPE.md). No jq needed (kubectl go-template).
set -euo pipefail
[[ $# -eq 2 ]] || { echo "usage: $0 <namespace> <pod>" >&2; exit 2; }
ns=$1; pod=$2
CTX=${KUBE_CONTEXT:-kind-rca-lab}
K() { kubectl --context "$CTX" "$@"; }

TPL='{{define "cs"}}  - {{.name}}: ready={{.ready}} restarts={{.restartCount}}{{with .state.running}} state=Running{{end}}{{with .state.waiting}} state=Waiting reason={{.reason}}{{with .message}} message={{.}}{{end}}{{end}}{{with .state.terminated}} state=Terminated reason={{.reason}} exitCode={{.exitCode}}{{with .message}} message={{.}}{{end}}{{end}}{{with .lastState.terminated}}
      lastState=Terminated reason={{.reason}} exitCode={{.exitCode}}{{with .message}} message={{.}}{{end}}{{end}}
{{end}}phase: {{.status.phase}}{{with .status.reason}} reason: {{.}}{{end}}{{with .status.message}} message: {{.}}{{end}}
conditions:{{range .status.conditions}}
  - {{.type}}={{.status}}{{with .reason}} reason={{.}}{{end}}{{with .message}} message={{.}}{{end}}{{end}}
initContainerStatuses:
{{range .status.initContainerStatuses}}{{template "cs" .}}{{end}}containerStatuses:
{{range .status.containerStatuses}}{{template "cs" .}}{{end}}'

echo "### POD"
K get pod "$pod" -n "$ns" -o wide
K get pod "$pod" -n "$ns" -o go-template="$TPL" || K get pod "$pod" -n "$ns" -o yaml

echo "### EVENTS"
ev=$(K get events -n "$ns" --field-selector "involvedObject.name=$pod" --sort-by=.lastTimestamp 2>/dev/null || true)
if [[ -z $ev ]]; then
  echo "(none)"
else
  echo "$ev" | sed -n 1p
  echo "$ev" | tail -n +2 | tail -n 20
fi

echo "### LOGS"
any=0
list=$(K get pod "$pod" -n "$ns" -o go-template='{{range .status.initContainerStatuses}}{{.name}} {{.restartCount}}{{"\n"}}{{end}}{{range .status.containerStatuses}}{{.name}} {{.restartCount}}{{"\n"}}{{end}}' 2>/dev/null || true)
while read -r cname restarts; do
  [[ -n ${cname:-} ]] || continue
  out=$(K logs "$pod" -n "$ns" -c "$cname" --tail=50 2>/dev/null | sed -E "s/^unable to retrieve container logs for .*/(logs unavailable)/" || true)
  if [[ -n $out ]]; then echo "--- container: $cname ---"; echo "$out"; any=1; fi
  if (( ${restarts:-0} > 0 )); then
    out=$(K logs "$pod" -n "$ns" -c "$cname" --previous --tail=50 2>/dev/null | sed -E "s/^unable to retrieve container logs for .*/(logs unavailable)/" || true)
    if [[ -n $out ]]; then echo "--- container: $cname (previous) ---"; echo "$out"; any=1; fi
  fi
done <<< "$list"
[[ $any -eq 1 ]] || echo "(none)"
