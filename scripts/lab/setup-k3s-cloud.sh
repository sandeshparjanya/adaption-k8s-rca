#!/usr/bin/env bash
# Alternative to setup.sh for a Linux cloud sandbox where nested kind fails
# (runc inside docker cannot start; sandbox forbids lowering oom_score_adj).
# Single-node k3s using host docker + a runc wrapper that drops oomScoreAdj. Lab use only.
# After: export KUBECONFIG=/etc/rancher/k3s/k3s.yaml KUBE_CONTEXT=default NO_PROXY=192.0.2.2,127.0.0.1,localhost
set -euo pipefail
docker info >/dev/null 2>&1 || { (dockerd >/tmp/dockerd.log 2>&1 &); sleep 10; }
command -v kubectl >/dev/null || { curl -fsSLo /usr/local/bin/kubectl https://dl.k8s.io/release/v1.33.1/bin/linux/amd64/kubectl; chmod +x /usr/local/bin/kubectl; }
command -v k3s >/dev/null || { curl -fsSLo /usr/local/bin/k3s "https://github.com/k3s-io/k3s/releases/download/v1.33.1%2Bk3s1/k3s"; chmod +x /usr/local/bin/k3s; }
if [ ! -f /usr/bin/runc.real ]; then
  mv /usr/bin/runc /usr/bin/runc.real
  cat > /usr/bin/runc <<'W'
#!/bin/bash
b=""; prev=""
for a in "$@"; do { [ "$prev" = "--bundle" ] || [ "$prev" = "-b" ]; } && b="$a"; case "$a" in --bundle=*) b="${a#--bundle=}";; esac; prev="$a"; done
if [ -n "$b" ] && [ -f "$b/config.json" ]; then jq 'del(.process.oomScoreAdj)' "$b/config.json" > "$b/config.json.tmp" && mv "$b/config.json.tmp" "$b/config.json"; fi
exec /usr/bin/runc.real "$@"
W
  chmod +x /usr/bin/runc
fi
# node IP must bypass the egress proxy or kubectl logs fails
export NO_PROXY=192.0.2.2,127.0.0.1,localhost,10.42.0.0/16,10.43.0.0/16,.svc,.cluster.local no_proxy=$NO_PROXY
pgrep -f 'k3s server' >/dev/null || (k3s server --docker --disable traefik,metrics-server --write-kubeconfig-mode 644 --node-name rca-lab-node >/tmp/k3s.log 2>&1 &)
export KUBECONFIG=/etc/rancher/k3s/k3s.yaml
for _ in $(seq 1 60); do kubectl get nodes 2>/dev/null | grep -q ' Ready' && break; sleep 3; done
kubectl label node rca-lab-node disk=ssd --overwrite
"$(dirname "$0")/prepull.sh"
kubectl get nodes
