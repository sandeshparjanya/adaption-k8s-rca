---
license: apache-2.0
base_model: Qwen/Qwen3.5-4B
library_name: peft
pipeline_tag: text-generation
language:
- en
tags:
- kubernetes
- sre
- root-cause-analysis
- lora
- devops
---

# k8s-rca-4b-v2: Kubernetes pod failure root-cause analysis (LoRA on Qwen3.5-4B)

## Summary
A LoRA adapter for `Qwen/Qwen3.5-4B` that reads a diagnostic bundle for one failing Kubernetes pod
(`kubectl` status, events, logs) and returns strict JSON: one of 15 root-cause categories, a short root cause
citing the evidence, and a concrete fix. It is small enough to run locally, so pod logs never have to leave your network.

On our held-out exams of real lab captures it scores 100% category accuracy (exam v1, 150 cases) and 100% (exam v2,
57 harder cases), versus 92.0% / 84.2% for the untrained Qwen3.5-4B with the same prompt. See Evaluation for caveats:
the exams are small and come from a single-node lab cluster.

A smaller variant fine-tuned on Qwen3.5-2B is also available: [`Sandeshparjanya/k8s-rca-qwen3.5-2b`](https://huggingface.co/Sandeshparjanya/k8s-rca-qwen3.5-2b) (exam v1 92.0%, exam v2 93.0%).

- Adapter: `Sandeshparjanya/k8s-rca-qwen3.5-4b` (this repo). GGUF: `Sandeshparjanya/k8s-rca-qwen3.5-4b-GGUF`. Code (lab, data pipeline, exams, eval, CLI): https://github.com/sandeshparjanya/adaption-k8s-rca. Dataset: `Sandeshparjanya/k8s-pod-failure-rca`.
- Built for the Adaption "Adaptive Intelligence Challenge".

## Intended use
- Assistive triage: given a failing pod's bundle, suggest the likely root-cause category and a first fix to try.
- Local/offline use by SREs, platform engineers and students (CLI, Ollama, or transformers).

Out of scope:
- Autonomous remediation. Do not pipe the `fix` field into `kubectl` or CI. A human must verify every suggested fix.
- Failures that are not single-pod failures (node, network-policy, control-plane, multi-pod outages).
- Non-English logs, and anything outside the 15 categories (the model must pick one of them).

## Input format
The model is trained on exactly the prompt produced by `build_prompt` in `scripts/prompt.py`: a fixed system
instruction listing the 15 categories, then the bundle, then `JSON:`.

```
<SYSTEM_PROMPT: "You are a Kubernetes SRE. ... Categories: - image_not_found: ... Respond with ONLY a JSON object ...">

=== DIAGNOSTIC BUNDLE ===
### POD
<kubectl get pod -o wide + state/reason/exit code/restarts summary>
### EVENTS
<kubectl get events for the pod, sorted, last 20>
### LOGS
<kubectl logs --tail=50 (and --previous if restarted); "(none)" if no container ever started>
=== END BUNDLE ===

JSON:
```
`scripts/lab/capture.sh <namespace> <pod>` produces the bundle. Always build the prompt with
`scripts.prompt.build_prompt` (the system prompt text with category descriptions is part of the training input).

## Output format
One JSON object, no prose, no code fences:
```json
{"category": "<one of 15>", "root_cause": "<1-2 sentences citing the evidence>", "fix": "<kubectl command or YAML change>"}
```
Categories: `image_not_found`, `image_pull_auth`, `oom_killed`, `app_crash_startup`, `missing_config_ref`,
`bad_command`, `liveness_probe_failure`, `readiness_probe_failure`, `insufficient_resources`,
`scheduling_constraints`, `volume_mount_failure`, `permission_denied`, `dependency_unreachable`,
`init_container_failure`, `ephemeral_storage_eviction`.

## How to use

### (a) transformers + peft
Qwen3.5 must be prompted through the chat template with thinking disabled (`enable_thinking=False`), and the
prompt must come from `build_prompt`. Greedy decoding was used for all reported numbers.
```python
import json, torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel
from scripts.prompt import build_prompt   # from the project repo

base = "Qwen/Qwen3.5-4B"
tok = AutoTokenizer.from_pretrained(base)
model = AutoModelForCausalLM.from_pretrained(base, torch_dtype=torch.bfloat16, device_map="auto")
model = PeftModel.from_pretrained(model, "Sandeshparjanya/k8s-rca-qwen3.5-4b")

bundle = open("bundle.txt").read()          # ### POD / ### EVENTS / ### LOGS
text = tok.apply_chat_template([{"role": "user", "content": build_prompt(bundle)}],
                               tokenize=False, add_generation_prompt=True, enable_thinking=False)
ids = tok(text, return_tensors="pt").to(model.device)
out = model.generate(**ids, max_new_tokens=400, do_sample=False)
print(json.loads(tok.decode(out[0][ids.input_ids.shape[1]:], skip_special_tokens=True)))
```
Adapter keys: the released adapter uses text-only keys (`base_model.model.model.layers.*`) so it loads on
`AutoModelForCausalLM`. See "Adapter note" below; if you load the raw Adaption download, PEFT silently ignores its
LoRA weights unless you run `scripts/adaption/fix_adapter_keys.py`.

### (b) Ollama / GGUF
A merged, Q4_K_M-quantized GGUF (2.7 GB) and a ready `Modelfile` (thinking disabled, temperature 0) are in
[`Sandeshparjanya/k8s-rca-qwen3.5-4b-GGUF`](https://huggingface.co/Sandeshparjanya/k8s-rca-qwen3.5-4b-GGUF).
Q4_K_M scores 98.7% on exam v1 and 96.5% on exam v2 (see Evaluation).
```bash
huggingface-cli download Sandeshparjanya/k8s-rca-qwen3.5-4b-GGUF --local-dir k8s-rca-gguf
cd k8s-rca-gguf && ollama create k8s-rca -f Modelfile
ollama run k8s-rca   # paste the full prompt from build_prompt
```
Also works with llama.cpp: `llama-server -m k8s-rca-4b-v2-Q4_K_M.gguf --jinja --chat-template-kwargs '{"enable_thinking":false}'`.

### (c) CLI
[`tools/k8s_rca.py`](https://github.com/sandeshparjanya/adaption-k8s-rca/blob/main/tools/k8s_rca.py) collects the bundle with kubectl, builds the prompt and prints category, root cause and fix:
```bash
python3 tools/k8s_rca.py my-pod -n prod --backend ollama --model k8s-rca
python3 tools/k8s_rca.py my-pod -n prod --backend hf --model Qwen/Qwen3.5-4B --adapter ./adapter
python3 tools/k8s_rca.py --bundle-file bundle.txt --backend ollama --model k8s-rca --json   # offline
```
Everything runs locally; nothing is sent to a hosted service unless you point `--base-url` at one. See `tools/README.md`.

## Training
- Method: Adaption AutoScientist, LoRA instruction tuning (prompt/completion pairs) on Qwen/Qwen3.5-4B.
- Data: 1,667 rows (`data/sft/train_v2.jsonl`):
  - 284 real captures from a local single-node k3s lab cluster with hand-written gold answers
    (v1: 154 + 66 lab rows; v2 added 64 captures from 8 new train-only scenarios aimed at ephemeral-storage
    scheduling vs eviction).
  - 1,383 synthetic rows from Adaption "adapt + expand" of the lab rows. The expansion used its own taxonomy, so
    these rows were relabeled into our 15 categories with `gemma-4-31b-it`.
- No employer or production data. Exam scenarios (`exam_*`) are refused by the training-data builder; 0 prompt
  overlap between train and exams (checked).
- Data card: `Sandeshparjanya/k8s-pod-failure-rca`. Hyperparameters were chosen by AutoScientist and are not fully recorded here.

## Evaluation
Task: classify a pod failure bundle into 1 of 15 categories (exact match), with strict JSON output.
All exam bundles are real captures from a lab k3s cluster, never used for training.

| Model | Exam v1 (150) acc | v1 F1 | Exam v2 hard, held-out (57) acc | v2 F1 | Valid JSON (v1/v2) |
|---|---|---|---|---|---|
| Qwen3.5-2B base | 72.0% | 0.667 | 61.4% | 0.559 | 96.7% / 100% |
| Qwen3.5-4B base | 92.0% | 0.896 | 84.2% | 0.801 | 99.3% / 100% |
| 2B fine-tuned (v1) | 92.0% | 0.922 | 93.0% | 0.911 | 98.7% / 100% |
| 4B fine-tuned (v1) | 97.3% | 0.972 | 93.0% | 0.911 | 100% / 100% |
| **4B fine-tuned (v2, this release)** | **100%** | **1.000** | **100%** | **1.000** | 100% / 100% |
| 4B v2 GGUF Q4_K_M (2.7 GB) | 98.7% | 0.987 | 96.5% | 0.964 | 100% / 100% |

Hardware variance: the same Q4_K_M GGUF scored 94.7% (54/57, F1 0.948) on exam v2 on an Apple Silicon Mac (llama.cpp, Metal) vs 96.5% on x86 CPU; borderline cases can flip with different GPU/CPU numerics.

- Exam v1: 150 captures, 30 scenarios (2 per category).
- Exam v2: 57 captures, 15 harder scenarios built after the v2 training data was frozen: multi-container pods where
  only a sidecar/init container fails, misleading logs, init-container resource requests, private images used only
  by init containers, probes that disagree with app logs.
- v2 training = v1 data + 64 lab captures from 8 new train-only scenarios targeting the v1 4B's only exam-v1 error
  (ephemeral-storage scheduling vs eviction). Because v2 targeted an exam-v1 error, exam v2 is the fairer
  generalization test; exam v1 is saturated.
- Caveats: lab-cluster data (single node, k3s); small exam sizes (exam v2: 2-4 captures per category); category
  accuracy only, root_cause/fix text is not graded.

## Limitations and bias
- Data comes from one single-node k3s lab cluster with a limited set of apps and images; real production clusters
  (multi-node, service meshes, custom operators, noisy logs) will differ. 100% on our exams does not imply 100% in the wild.
- English only. Only the category is graded; root-cause and fix text can be wrong or generic, so verify before acting.
- Small exams (150 and 57 items); no confidence intervals reported.
- 1,383 of 1,667 training rows are synthetic, with labels assigned by an LLM relabeler (`gemma-4-31b-it`) and not
  individually human-reviewed.
- No real production data was used; the model has not been evaluated on it.
- Forced single-label output: pods with several simultaneous faults get one category.

## Adapter note
Adaption AutoScientist trains Qwen3.5 adapters on the multimodal class (`Qwen3_5ForConditionalGeneration`), so keys
are named `model.language_model.*`. Loading on the text-only `AutoModelForCausalLM` drops them silently. The released
adapter has been rewritten to text-only keys with `scripts/adaption/fix_adapter_keys.py`
(`python3 scripts/adaption/fix_adapter_keys.py <adapter_dir> <out_dir>`). The Adaption download is a zstd tar despite
its `.tgz` name.

## Other variants
- `Qwen/Qwen3.5-2B` fine-tune: exam v1 92.0% (F1 0.922), exam v2 93.0% (F1 0.911). Base 2B: 72.0% / 61.4%.

## Citation
```bibtex
@misc{k8s_rca_2026,
  title  = {k8s-rca: a small open model for Kubernetes pod failure root-cause analysis},
  author = {Sandesh Parjanya},
  year   = {2026},
  howpublished = {\url{https://huggingface.co/Sandeshparjanya/k8s-rca-qwen3.5-4b}}
}
```
