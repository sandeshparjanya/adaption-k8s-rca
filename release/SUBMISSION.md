# k8s-rca: a small open model that explains Kubernetes pod failures

**One line:** GitOps keeps your config correct; k8s-rca explains the failures GitOps can't prevent, inside the alerts and pull requests your team already uses.

## Links
- Model (main, LoRA on Qwen3.5-4B): https://huggingface.co/Sandeshparjanya/k8s-rca-qwen3.5-4b
- GGUF for Ollama / llama.cpp (2.7 GB, runs on a laptop, no GPU): https://huggingface.co/Sandeshparjanya/k8s-rca-qwen3.5-4b-GGUF
- Small variant (Qwen3.5-2B): https://huggingface.co/Sandeshparjanya/k8s-rca-qwen3.5-2b
- Dataset (train + 2 held-out exams): https://huggingface.co/datasets/Sandeshparjanya/k8s-pod-failure-rca
- Kaggle model (3 variants): https://www.kaggle.com/models/sandeshparjanya/k8s-rca
- Kaggle dataset: https://www.kaggle.com/datasets/sandeshparjanya/k8s-pod-failure-rca
- Code (lab, data pipeline, exams, eval, CLI): https://github.com/sandeshparjanya/adaption-k8s-rca

## The problem
When a pod fails, an engineer runs `kubectl describe`, `get events` and `logs`, then pieces the story together. That takes minutes per incident, needs experience, and is hardest at 3 a.m. Most production clusters run GitOps (Flux / Argo CD), which catches config mistakes in review and testing. But GitOps cannot stop runtime failures: out-of-memory under real traffic, a database or cache going down, disk-pressure evictions, capacity limits, expired registry credentials, probes failing under load. And when a rollout breaks, Flux reports *that* a health check failed, not *why*.

## What k8s-rca does
Reads a pod failure bundle (pod status, events, logs) and returns JSON:
`{"category": ..., "root_cause": ..., "fix": ...}` over 15 failure categories (OOMKilled, image not found, image pull auth, bad command, app crash, missing config, liveness/readiness probes, insufficient resources, scheduling constraints, volume mount, permission denied, dependency unreachable, init container failure, ephemeral-storage eviction).

A CLI (`tools/k8s_rca.py`) collects the bundle with kubectl and prints the diagnosis in seconds. It runs locally, so logs never leave your network.

## Where it fits in a GitOps workflow
1. **Alerts with answers:** Flux notification-controller sends failure alerts to a webhook. That webhook runs k8s-rca on the failing pods, so the Slack/Teams alert arrives with the cause and the fix attached.
2. **Pre-merge in CI:** deploy the change to a throwaway kind cluster. If a pod fails, k8s-rca posts the diagnosis as a pull request comment, so the fix happens before merge.
3. **Fast triage of bad rollouts:** GitOps rolls a bad commit out to many clusters at once. One category + cause per failing pod helps choose rollback vs fix-forward quickly.
4. **Runtime failures GitOps can't prevent:** about half of the 15 categories are failures where the YAML was right but the environment changed.

## Results (improvement over baseline)
All exam cases are real captures from a lab cluster. Exam scenarios are never used for training (enforced in code; 0 prompt overlap checked).

| Model | Exam v1 (150) | Exam v2: hard, held-out (57) |
|---|---|---|
| Qwen3.5-2B untrained | 72.0% | 61.4% |
| Qwen3.5-4B untrained (baseline) | 92.0% | 84.2% |
| 2B fine-tuned | 92.0% | 93.0% |
| **4B fine-tuned v2 (release)** | **100%** | **100%** |
| 4B v2 GGUF Q4_K_M (2.7 GB) | 98.7% | 96.5% |

- Exam v2 was written *after* the v2 training data was frozen: multi-container pods where only a sidecar or init container fails, misleading logs ("db connected" before a config crash), init-container resource requests, probes that disagree with app logs. The untrained 4B drops 8 points on it; the fine-tuned model does not.
- The 2B fine-tune beats the untrained 4B on the hard exam (93.0% vs 84.2%) at half the size.
- Valid JSON: 100% for the release model on both exams.
- Verified on a local Apple Silicon Mac: the 2.7 GB GGUF scored 94.7% on the hard exam via llama.cpp (vs 96.5% on x86 CPU).

## Dataset quality and originality
- **Real failures, not invented text:** 100+ failure scenarios applied to a real k3s lab cluster, with the resulting status/events/logs captured by script. Gold cause and fix written per scenario.
- **Train/exam separation by construction:** exam scenarios use different images, workloads and setups; scripts refuse to put any exam scenario into training.
- **Targeted iteration:** v1's only exam error (ephemeral-storage scheduling vs eviction) drove 8 new train-only scenarios for v2; the fix was then confirmed on a brand-new hard exam.
- 1,667 training rows: 284 real lab captures + 1,383 rows from Adaption Adaptive Data (adapt + expand), relabeled into our 15-category taxonomy.
- No employer or production data.

## Use of Adaption
- **Adaptive Data:** adapt + expand turned 154 lab captures into 1,500 similar cases (17 credits).
- **AutoScientist:** trained Qwen3.5-2B and Qwen3.5-4B (v1 and v2) with LoRA instruction tuning; win rate rose from 0.553 (v1) to 0.611 (v2) for the 4B.
- **Visualize:** used to audit the final 1,667-row training set (chart: `release/img/visualize_rows_by_category.png`).
  - *Balance:* all 15 categories are covered; the largest (app crash at startup, 212 rows; dependency unreachable, 205) are about 4x the smallest (init container failure, 50). This matches our own counts. Despite being the smallest class, init container failure scores 100% on both exams for the release model, so the imbalance did not hurt it.
  - *Diversity:* mean within-category similarity is highest for bad command (0.385) and init container failure (0.364), and lowest for dependency unreachable (0.081). These two high-similarity classes come mostly from repeated lab scenarios; Visualize confirmed where more variety would help most in a future version.
- Total spend: about 17 credits (training runs were covered by the AutoScientist voucher).

## Release quality
- Model card with intended use, input/output format, usage for transformers, Ollama, llama.cpp and the CLI, full results and limitations.
- Dataset card with per-category counts, provenance and leakage guarantees.
- Reproducible: lab setup, scenarios, capture, data build, training upload, scoring and GGUF build scripts are all in the repo.

## Limitations (honest)
- Assistive triage: a human verifies the fix before applying it.
- Lab data from a single-node k3s cluster; busy production clusters will be harder than our exams.
- Exams are small (exam v2: 2-4 cases per category); only the category is scored, not the free-text cause and fix.
- Reads pod-level signals only, not Flux/Helm controller errors.

## Future work
- Flux / Helm failure categories (Kustomization build errors, Helm render errors, source auth), trained the same lab way.
- A ready-made Flux alert webhook and a GitHub Action for pre-merge diagnosis.
- Grade the free-text root cause and fix, not only the category.
