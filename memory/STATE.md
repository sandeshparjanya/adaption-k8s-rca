# STATE (read this first)

Phase: 7 - v2 4B SUCCEEDED (win 0.611), adapter at /root/models/adapters/k8s-rca-4b-v2-text, exam scoring running (eval/preds_trained_qwen35_4b_v2.jsonl, resumable). Run 310895a2-edbe-496c-a046-c28e248bf6c2 on dataset 74521c4f (train_v2 1667 rows = v1 + lab_r4 64). 0 credits (balance 982.90 unchanged).
  When done: download (zstd tar) -> fix_adapter_keys.py -> /root/models/adapters/k8s-rca-4b-v2-text -> score -> eval/trained_report_4b_v2.md vs v1 97.3%.
  v1 TRAINED 4B = 97.3% / F1 0.972. After v2: release prep (cards, GGUF, publish - ask user)
Updated: 2026-11-28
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
1. DONE: exam 150 real captures (eval/exam.jsonl). Baseline Qwen3.5-4B (thinking off) = 92.0% acc, macro-F1 0.896 (eval/baseline_report.md).
   Misses: init_container_failure 0/10 (labels underlying cause), 1 app_crash->bad_command. Exam is easy for 4B.
2. Baseline Qwen3.5-0.8B = 15.3% acc, JSON valid 25%, macro-F1 0.187. User chose to train 0.8B (pitch: fine-tuned 0.8B vs 4B base 92%).
3. DONE: data/lab_raw_r2 = 123 more train captures (total 154 real train rows).
   ADAPTION key saved as proxy-injected network secret for api.prod.adaptionlabs.ai (set ADAPTION_API_KEY=proxy-injected for SDK).
4. Data: Adaption adapt+expand DONE (17 cr) -> data/adaption/adapted_v1.jsonl (154 orig + 1500 'similar'). Similar rows used their OWN taxonomy -> relabeling via Responses API gemma-4-31b-it (scripts/adaption/relabel.py, resumable, ~0.15 cr, user approved) -> data/adaption/relabeled_v1.jsonl, then scripts/build_final_sft.py -> data/sft/train_v1.jsonl. DONE: train_v1.jsonl = 1603 rows (154 lab + 66 lab_r3 + 1383 relabeled). lab_r3 = 8 new train-only scenarios for weak classes (init now 50, bad_command 65).
   Lab restart after container reset: bash scripts/lab/setup-k3s-cloud.sh (node survives; ignore final exit 1).
   Uploaded raw: dataset f86affd6-6e1f-4a76-96fa-6b3eba01cdb4 (k8s-rca-train-v1-1603, 1603 rows, free). User checks AutoScientist price in app.
   App offers no 0.8B; user launched Qwen3.5-2B run 93726cc6-8d29-4d92-9c81-cbd4dcee8432 (3 iters, 5 epochs, LoRA r32) = 0 credits via voucher AdaptYourWorld (free month of AutoScientist).
   2B baseline running locally -> eval/preds_baseline_qwen35_2b.jsonl. 0.8B is DEPRECATED on Adaption (API 400); smallest trainable = Qwen3.5-2B. Spare dataset copy 4964d964-2d1b-4910-95fa-a8099e7ec619 (one run per dataset at a time).
   (old) NEXT: AutoScientist on Qwen/Qwen3.5-0.8B (ask user; price shown in app).
5. CLI DONE: tools/k8s_rca.py (+tests, README; backends via eval/run_baseline.make_gen; default ollama model name "k8s-rca").
6. 2B base = 72.0% acc, F1 0.667, JSON 96.7% (eval/baseline_report_2b.md). 2B run SUCCEEDED (win 0.845, 1 iter); adapter at /root/models/adapters/k8s-rca-2b (download is ZSTD tar, not gzip; base_model togethercomputer/Qwen3.5-2B = Qwen3.5-2B). GOTCHA: adapter keys are model.language_model.* -> PEFT silently drops them on AutoModelForCausalLM; fix with scripts/adaption/fix_adapter_keys.py (-> /root/models/adapters/*-text). TRAINED 2B = 92.0% acc, F1 0.922, JSON 98.7% (eval/trained_report_2b.md) vs base 2B 72.0%/0.667 and base 4B 92.0%/0.896. Scoring trained 4B next.
   4B run SUCCEEDED (win 0.553, 3 iters). TRAINED 4B = 97.3% acc, F1 0.972, JSON 100% (eval/trained_report_4b.md). Only misses: 4x insufficient_resources->ephemeral_storage_eviction (exam_alpine_ephemeral). Offered user optional v2 retrain w/ new train-only scenarios for ephemeral-sched + nginx uid1000.
   When runs finish: download adapters, score 2B+4B on exam, 31B reference, model card, GGUF, publish HF + Kaggle (ask user).

## Risks
- CPU-only inference here: 4B on 150 exam cases may take hours. Mac mini Remote Control folder "code" not usable from cloud (check app version / folder location).
- Train captures differ only by names across repeats -> low diversity; Adaption expansion needed.
