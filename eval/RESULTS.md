# Results

Task: classify a Kubernetes pod failure bundle (pod status, events, logs) into 1 of 15 root-cause categories, plus root cause + fix, as JSON.
All exam bundles are real captures from a lab k3s cluster. Exam scenarios are never used for training (enforced by scripts; 0 prompt overlap checked).

| Model | Exam v1 (150) acc | v1 F1 | Exam v2 hard, held-out (57) acc | v2 F1 | Valid JSON (v1/v2) |
|---|---|---|---|---|---|
| Qwen3.5-2B base | 72.0% | 0.667 | 61.4% | 0.559 | 96.7% / 100% |
| Qwen3.5-4B base | 92.0% | 0.896 | 84.2% | 0.801 | 99.3% / 100% |
| 2B fine-tuned (v1) | 92.0% | 0.922 | 93.0% | 0.911 | 98.7% / 100% |
| 4B fine-tuned (v1) | 97.3% | 0.972 | 93.0% | 0.911 | 100% / 100% |
| **4B fine-tuned (v2, release)** | **100%** | **1.000** | **100%** | **1.000** | 100% / 100% |
| 4B v2 GGUF Q4_K_M (2.7 GB, llama.cpp) | 98.7% | 0.987 | 96.5% | 0.964 | 100% / 100% |

- Exam v1: 150 captures, 30 scenarios (2 per category).
- Exam v2: 57 captures, 15 harder scenarios built AFTER the v2 training data was frozen: multi-container pods where only a sidecar/init container fails,
  misleading logs, init-container resource requests, private images used only by init containers, probes that disagree with app logs.
- v2 training = v1 data + 64 lab captures from 8 new train-only scenarios targeting the v1 4B's only exam-v1 error (ephemeral-storage scheduling vs eviction).
  Because v2 targeted an exam-v1 error, exam v2 is the fairer generalization test.
- Caveats: lab-cluster data (single node, k3s); small exam sizes (exam v2: 2-4 captures per category); category accuracy only, root_cause/fix text not graded.
- Per-model reports: eval/trained_report_*.md, eval/baseline_report*.md, eval/report_v2_*.md.
- GGUF Q4_K_M misses: exam v1 2x private quay image -> image_not_found; exam v2 2x projected ConfigMap volume -> missing_config_ref. Reports: eval/report_gguf_q4_*.md.
- Hardware variance: the same Q4_K_M GGUF scored 94.7% (54/57, F1 0.948) on exam v2 on an Apple Silicon Mac (llama.cpp, Metal) vs 96.5% on x86 CPU; borderline cases can flip with different GPU/CPU numerics.
