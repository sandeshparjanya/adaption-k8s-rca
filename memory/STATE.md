# STATE (read this first)

Phase: 3 - Exam + baseline (in progress)
Updated: 2026-11-26
DEADLINE: 17 Dec 2026 23:59 (submission window opens 10 Dec). User: 2-3 h/week.

## Done
- Scope: docs/SCOPE.md. Adaption platform facts: docs/ADAPTION_NOTES.md (SDK `adaption`, env ADAPTION_API_KEY,
  SFT min 1000 rows, download = LoRA adapter .tgz, NO custom eval -> we score locally; no AutoScientist estimate API, quote shown in app).
- Lab runs IN THE CLOUD SESSION (kind fails here): scripts/lab/setup-k3s-cloud.sh (single-node k3s on host docker + runc wrapper).
  Env vars: KUBECONFIG=/etc/rancher/k3s/k3s.yaml KUBE_CONTEXT=default NO_PROXY=192.0.2.2,127.0.0.1,localhost
- data/lab_raw: 31 real train captures, all categories, verified signals. Docker Hub rate-limits bad-tag lookups -> image_not_found uses ECR/MCR.
- Tooling: scripts/prompt.py, scripts/lab/answers.json (gold per variant), scripts/build_sft.py, eval/build_exam.py, eval/score.py, eval/run_baseline.py
- Cloud env "adaption-k8s-rca" allows adaption docs/api + huggingface hosts.

## Next actions
1. [claude] Finish exam capture (eval/raw, 150) -> eval/build_exam.py -> commit. Spot-check permission_denied/exam_nginx_uid1000 gold.
2. [claude] Baseline: Qwen/Qwen3.5-4B (planned base model) via run_baseline.py --backend hf on CPU -> eval/baseline_report.md
3. [claude] More train captures: run.sh --repeats 4 into new out dir(s) (run.sh overwrites <variant>-1.txt; use --out data/lab_raw_r2 etc.)
4. [user decision] Data scale-up to >=1000 rows via Adaption Invent/Expand (estimate=True first, free) -> then AutoScientist SFT on Qwen3.5-4B. Needs ADAPTION_API_KEY as a network secret / env.
5. Download adapter, score locally vs baseline, model card, publish HF + Kaggle.

## Risks
- CPU-only inference here: 4B on 150 exam cases may take hours. Mac mini Remote Control folder "code" not usable from cloud (check app version / folder location).
- Train captures differ only by names across repeats -> low diversity; Adaption expansion needed.
