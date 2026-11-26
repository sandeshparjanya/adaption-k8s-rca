#!/usr/bin/env bash
# Usage: scripts/lab/setup.sh        (idempotent; creates kind cluster "rca-lab")
# Needs: docker, kind, kubectl. Taints worker2 so some scheduling cases are reproducible.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
CLUSTER=rca-lab
for b in docker kind kubectl; do command -v "$b" >/dev/null || { echo "missing: $b" >&2; exit 1; }; done
if kind get clusters 2>/dev/null | grep -qx "$CLUSTER"; then
  echo "cluster $CLUSTER already exists"
else
  kind create cluster --name "$CLUSTER" --config "$HERE/kind-config.yaml"
fi
K="kubectl --context kind-$CLUSTER"
$K wait --for=condition=Ready nodes --all --timeout=180s
$K taint nodes "$CLUSTER-worker2" dedicated=batch:NoSchedule --overwrite
$K get nodes -L disk
$K get storageclass
echo "ready. next: scripts/lab/run.sh --repeats 1 --category oom_killed"
