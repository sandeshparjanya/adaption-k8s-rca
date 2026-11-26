#!/usr/bin/env bash
# Usage: scripts/lab/prepull.sh [docker|kind]
# Pre-pulls every image the scenarios use (except the intentionally broken pull cases), with retries,
# so Docker Hub rate limits (429) don't pollute captured events.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); MODE=${1:-docker}
imgs=$(grep -rhoE '^\s*image: *\S+' "$HERE/scenarios" --include=*.yaml \
  --exclude-dir=image_not_found --exclude-dir=image_pull_auth | awk '{print $2}' | sort -u)
for i in $imgs; do
  for t in 1 2 3 4 5 6; do docker pull -q "$i" >/dev/null 2>&1 && { echo "ok $i"; break; }; echo "retry $i ($t)"; sleep $((t*20)); done
  [ "$MODE" = kind ] && kind load docker-image "$i" --name rca-lab >/dev/null
done
