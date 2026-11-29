# Lab: reproduce failures in kind and capture bundles

Prerequisites (on your laptop): Docker, [kind](https://kind.sigs.k8s.io), kubectl, bash 3.2+ (macOS ok), internet for image pulls. No jq needed.

```bash
scripts/lab/setup.sh                                   # once: cluster "rca-lab" (1 cp + 2 workers; worker1 disk=ssd, worker2 tainted)
scripts/lab/run.sh --repeats 1 --category oom_killed   # smoke test one category
scripts/lab/run.sh --repeats 5                         # TRAIN variants -> data/lab_raw/<category>/<variant>-<i>.txt + labels.jsonl
scripts/lab/run.sh --exam --repeats 5 --out eval/raw   # EXAM variants only (exam_*) -> eval/raw/
scripts/lab/capture.sh <ns> <pod>                      # bundle for any pod (### POD / ### EVENTS / ### LOGS)
kind delete cluster --name rca-lab                     # cleanup
```

## Scenarios
`scenarios/<category>/<variant>.yaml`, 15 categories x 4 variants (2 train + 2 exam). The `# rca-category:` comment header is the only place the label appears (not a k8s label, so it is never in a bundle). Placeholders `__NAME__` / `__NS__` are substituted by `run.sh` with random realistic names.

- Files named `exam_*` are exam-only. `run.sh` skips them by default; with `--exam` it runs ONLY them. `--exam` requires an `--out` path containing `eval`, and a train run refuses an `eval` path, so exam data cannot end up in `data/`.
- Add variants by dropping a new YAML into the category dir (keep the container name `app`, no category words in names/logs).

## Timing
Each scenario waits (poll, max `WAIT_TIMEOUT`=150s) for a category-specific signal, then settles 5-15s. Typical 20-60s per capture, so ~30 min per pass over the 30 train variants, ~30 min per pass over the 30 exam variants (150 exam cases = 5 repeats = ~2.5 h). First run is slower (image pulls). Runs are sequential; run categories in separate terminals (`--category`) with the same cluster to parallelise (each uses its own random namespace).

## Notes
- `run.sh` skips (with a WARN) any run whose failure did not manifest in time, so a mislabeled capture is never written.
- The tainted worker2 shows up in every FailedScheduling message (`untolerated taint {dedicated: batch}`), as does the control-plane taint; that is realistic noise.
- Env: `KUBE_CONTEXT` (default `kind-rca-lab`), `WAIT_TIMEOUT`.
