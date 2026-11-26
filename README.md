# adaption-k8s-rca

A small, self-hostable open model that reads Kubernetes pod failure information (status, events, logs) and identifies the root cause and fix. Built for the Adaption Adaptive Intelligence Challenge.

Status: work in progress. See `memory/STATE.md`.

## Layout
- `scripts/`: lab setup, failure injection, data collection, publishing
- `data/`: training data (generated + lab captures)
- `eval/`: held-out exam set + scoring (never used for training)
- `docs/`: model card, reproducibility notes
- `memory/`: project memory for AI-assisted sessions
