---
license: apache-2.0
task_categories:
- text-generation
- text-classification
language:
- en
tags:
- kubernetes
- sre
- root-cause-analysis
size_categories:
- 1K<n<10K
configs:
- config_name: train
  data_files:
  - split: train
    path: data/train.jsonl
- config_name: exam_v1
  data_files:
  - split: test
    path: data/exam_v1.jsonl
- config_name: exam_v2
  data_files:
  - split: test
    path: data/exam_v2.jsonl
---

# k8s-rca-dataset: Kubernetes pod failure diagnostics with root-cause labels

Code to regenerate the data and run the exams: https://github.com/sandeshparjanya/adaption-k8s-rca

Training data and two held-out exams for `Sandeshparjanya/k8s-rca-qwen3.5-4b`. Each example is a diagnostic bundle for one failing
pod (`### POD`, `### EVENTS`, `### LOGS`) with a gold JSON answer `{category, root_cause, fix}` over 15 categories.

## Files
| File | Rows | Purpose |
|---|---|---|
| `data/train.jsonl` | 1,667 | SFT training data |
| `data/exam_v1.jsonl` ("exam v1") | 150 | held-out exam, 10 per category, 30 scenarios |
| `data/exam_v2.jsonl` ("exam v2") | 57 | harder held-out exam, 15 scenarios |

### Fields
- Train: `prompt` (full prompt from `scripts/prompt.py build_prompt`, including the system instruction), `completion`
  (JSON string with category, root_cause, fix), `source` (`lab` = real capture, `adaption_similar` = synthetic), `category`.
- Exams: `id`, `prompt`, `completion`, `category`, `variant` (scenario name).

### Train rows per category (1,667)
| category | rows | category | rows |
|---|---|---|---|
| app_crash_startup | 212 | missing_config_ref | 120 |
| dependency_unreachable | 205 | readiness_probe_failure | 90 |
| liveness_probe_failure | 162 | ephemeral_storage_eviction | 87 |
| permission_denied | 129 | scheduling_constraints | 82 |
| insufficient_resources | 124 | image_not_found | 66 |
| oom_killed | 113 | bad_command | 65 |
| volume_mount_failure | 99 | image_pull_auth | 63 |
| init_container_failure | 50 | | |

By source: 284 `lab` rows, 1,383 `adaption_similar` rows.

Exam v1: 10 per category (15 x 10 = 150). Exam v2 (57): 4 per category except app_crash_startup 3 and
dependency_unreachable 2.

## How the data was generated
1. Scenarios: `scripts/lab/scenarios/<category>/<variant>.yaml` (15 categories; train variants plus `exam_*` exam variants).
   Each is applied to a real single-node k3s cluster (`scripts/lab/setup-k3s-cloud.sh`; a kind setup is also provided)
   by `scripts/lab/run.sh` with randomized names; `scripts/lab/capture.sh` collects the bundle
   (`kubectl get pod`, describe summary, events, logs incl. `--previous`). A run is dropped if its failure signal did not manifest.
2. Gold answers: `scripts/lab/answers.json` holds the hand-written root_cause and fix per scenario variant.
3. Lab rows: 284 train captures (154 + 66 + 64 from three rounds of train-only scenarios; v2 added the last 64 from 8 new scenarios).
4. Synthetic rows: the 154 first-round lab rows were expanded with Adaption "adapt + expand" into 1,500 "similar" rows
   (1,383 survived into the final set). The expansion used its own taxonomy, so every synthetic row was relabeled into our
   15 categories with `gemma-4-31b-it` (`scripts/adaption/relabel.py`). Labels on synthetic rows are LLM-assigned and not individually human-reviewed.
5. Final assembly: `scripts/build_sft.py`, `scripts/build_final_sft.py`.
6. Exam v2 scenarios (`exam_h_*`) were written after the v2 training data was frozen.

## Leakage guarantees
- `scripts/build_sft.py` refuses `exam_*` variants and any input path under `eval/`; `run.sh --exam` only writes under an `eval` path
  and train runs refuse it.
- Exact prompt overlap between train_v2 and exam v1 / exam v2 checked: 0 / 0.
- Exam scenarios use different manifests from training scenarios. Note that train and exam share the same cluster and some base
  images, so they are not independent of environment.

## Privacy and provenance
No employer or production data. Lab captures come from a local cluster with randomized names; synthetic rows derive from those lab captures.
Logs are produced by the lab workloads only.

## Limitations
- Single-node k3s lab; limited app and image variety; repeated captures of one scenario differ mostly in names, so diversity is lower than the row count suggests.
- 83% of train rows are synthetic with LLM-assigned labels.
- English only; one label per pod; exams are small (150 and 57), category-level grading only.
- Not suitable for estimating real-world production accuracy.

## Citation
```bibtex
@misc{k8s_rca_dataset_2026,
  title  = {k8s-rca-dataset},
  author = {Sandesh Parjanya},
  year   = {2026},
  howpublished = {\url{https://huggingface.co/datasets/Sandeshparjanya/k8s-pod-failure-rca}}
}
```
