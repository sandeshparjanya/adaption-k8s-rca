# Adaption platform notes (for k8s-RCA classifier)

Source: docs.adaptionlabs.ai/llms-full.txt (downloaded 2026-11). Paths below are doc page paths.
UNKNOWN in docs = marked **[not documented]**. Treat all numbers as "as of doc download".

## 1. Credit pricing (all concrete numbers in docs)
- **No per-row or per-run price list is published. AutoScientist cost is NOT a fixed number.**
- Estimates (nothing charged): `estimate=True` on `datasets.adapt | augment | translate | localize | extend_trajectories | invent`
  (`/adaptive-data-quickstart`, `/adaptive-data/expand-data`, `/adaptive-data/invent-a-dataset`, `/introduction/faq`).
  Read `.estimated_credits_consumed` (adapt/augment...) or `.estimated_credits` + `.available_credits` (invent). Adapt also gives `estimated_minutes`.
- Credits are "estimated from row limit + rows added by translate/localize"; actual usage can vary (FAQ). Dedup runs after sampling so output rows can be < max_rows.
- Concrete numbers found:
  - Expand blocks (`/adaptive-data/configure-adaptive-data`): 1 credit per 100 rows (rounded up), on top of adaptation; each count capped at 100,000.
  - Multimodal adapt: 10 credits per 100 output rows (`creditMultiplier`), text-only uses a different (undisclosed) rate.
  - Document extraction: quote via `datasets.get_preprocessing_credits(id)` (pages x rate, undisclosed). Not relevant to us.
  - Translate/localize/invent expansions billed on OUTPUT row count.
  - Responses API (inference), `/inference-stacks/models`: credits per 1M tokens (input (cached) / output):
    gemma-4-31b-it 0.09 (0.05)/0.34; glm-5.2 1.40 (0.26)/4.40; qwen3.5-397b 0.55 (0.23)/3.50; gemma-4-26b-a4b-it 0.077 (0.043)/0.26;
    qwen3.8-27b 0.039 (0.0039)/1.25; deepseek-v4-flash 0.045 (0.0015)/0.14; glm-5.3-flash 0.15 (0.03)/0.50;
    nemotron-SEA-LION-v4.8-120b-a12b 0.08 (0.016)/0.45; qwen-SEA-LION-v5-397b-a17b-plus 0.55 (0.23)/3.50.
    (Cheap: judging/labeling thousands of rows with a hosted model costs a few credits.)
- **AutoScientist cost**: no estimate mode in SDK/API/MCP (`/tools/mcp`: "create_autoscientist_run has no estimate mode"). The app's
  "Confirm your optimization choices" order summary shows cost separately for: domain expansion, diversity expansion, AutoScientist training
  (`/runbooks/autoscientist-app-walkthrough`, Step 3+5). Augmentation rows are "priced and sized before training" and sliders show live credits.
  So: **get the quote from the app UI before launch** (or launch with no augmentation = smallest bill). Presumably scales with rows x iterations x model size [inferred].
  `recommend_hyperparams` returns the recipe only, not cost. MCP `create_autoscientist_run` accepts an optional `voucher` code (SDK: not seen).
- Unused credits never expire; monthly credits stack on balance (FAQ).

## 2. AutoScientist base models (`/autoscientist/supported-models`; runtime list: `client.autoscientist.list_models()`)
Omit `model` to let it pick. Min rows: SFT 1,000 all models; DPO 12,000; 10,000 for Gemma>=26B, Qwen>=35B, NVIDIA. 20k rows = recommended, not required.
Batch: one valid value per model ("max"); don't override. `lora_r` 1-64 on all (alpha = 1x or 2x r). Context = training ctx, longer rows truncated.
| model ID | size | train | ctx SFT/DPO | max batch SFT/DPO (grad acc) | min rows |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-0.8B | 0.8B | lora | 131072/131072 | 8/8 (1) | 1000 |
| meta-llama/Llama-3.2-3B-Instruct | 3B | lora,full | 131072/65536 | 8/8 (1) | 1000 |
| google/gemma-3-4b-it | 4B | lora,full | 131072/65536 | 8/8 (1) | 1000 |
| Qwen/Qwen3.5-4B (listed under multimodal) | 4B | lora | 131072/65536 | 8/8 (1) | 1000 |
| mistralai/Mistral-7B-Instruct-v0.2 | 7B | lora | 32768/32768 | 16/8 (1) | 1000 |
| Qwen/Qwen3.5-9B (multimodal list) | 9B | lora | 65536/49152 | 8/8 (1) | 1000 |
| openai/gpt-oss-20b | 20B | lora | 131072/65536 | 1/1 (8) | 1000 |
| google/gemma-3-27b-it-VLM | 27B | lora | 32768/24576 | 8/8 (1) | 1000 |
| nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 | 30B | lora | 65536/32768 | 8/8 (1) | 10000 |
| google/gemma-4-31B-it | 31B | lora,full | 49152/24576 | 4/4 (2) | 10000 |
| google/gemma-4-31B-it-VLM | 31B | lora | 24576/12288 | 8/8 (1) | 1000 |
| Qwen/Qwen3.6-35B-A3B | 35B | lora | 65536/32768 | 8/8 (1) | 10000 |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 46.7B | lora,full | 32768/16384 | 8/8 (1) | 1000 |
| meta-llama/Llama-3.3-70B-Instruct-Reference | 70B | lora,full | 24576/12288 | 8/8 (1) | 1000 |
| meta-llama/Llama-4-Scout-17B-16E-Instruct | 109B | lora | 65536/12288 | 8/8 (1) | 1000 |
| openai/gpt-oss-120b | 120B | lora | 65536/32768 | 2/2 (8) | 1000 |
| nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | 120B | lora | 49152/24576 | 2/2 (4) | 10000 |
| Qwen/Qwen3.5-122B-A10B | 122B | lora | 65536/32768 | 16/16 (1) | 10000 |
| google/gemma-3-4b-it-VLM | 4B | lora | 32768/32768 | 8/8 (1) | 1000 |
App "Tiny AutoScientist" = only models <10B (`/autoscientist/running-autoscientist`); in SDK pin `model=` yourself.

## 3. Downloading the model (`/autoscientist/download-the-model`)
- `GET /api/v1/autoscientist/{id}/download` streams a compressed tar (`.tgz`), best iteration (not necessarily last). Not a presigned URL.
- Format: **LoRA adapter (safetensors), not merged**, for lora runs. Typical contents: `adapter_config.json`, `adapter_model.safetensors`, `tokenizer.json`, `trainer_state.json`, ...
  (Full-FT runs [only some models]: layout not documented.) Merge yourself with PEFT `merge_and_unload()` if you want full weights.
- HF/Kaggle export: **no one-click export documented**. Docs: create empty HF repo, upload extracted files manually. App results page has "Weights export".
  (HF/Kaggle are supported for dataset IMPORT only.) Base model licence still applies (Qwen3.5 / Gemma terms) when publishing.
- Check `run.download_available` first. Alignment (DPO) runs: download belongs to DPO stage, unavailable during SFT->DPO handoff.

## 4. SDK
- `pip install "adaption>=0.9.0"` (>=0.7.0 for AutoScientist; >=0.9.0 for binary-safe `datasets.download`). Python.
- Auth: env `ADAPTION_API_KEY` (key prefix `pt_live_...`; create at adaptionlabs.ai/app/settings?tab=api_keys). `Adaption(api_key=...)` also works.
- Base URL: `https://api.prod.adaptionlabs.ai/api/v1` (Bearer auth); SDK default, no need to set.
```python
import time; from adaption import Adaption
c = Adaption()
# A) local file -> raw (no adaptation, rows used as-is). csv/json/jsonl/parquet
ds = c.datasets.upload_file("train.jsonl", processing_mode="raw",
        column_mapping={"prompt": "prompt", "completion": "completion"})
c.datasets.wait_for_completion(ds.dataset_id)           # or poll get_status(); row_count not None
# B) or adapt (changes/improves rows; costs credits)
c.datasets.upload_file("train.jsonl")                    # then:
est = c.datasets.adapt(id, column_mapping={"prompt":"p","completion":"c"}, job_specification={"max_rows":500}, estimate=True)
print(est.estimated_credits_consumed)
c.datasets.adapt(id, column_mapping=..., job_specification=...); c.datasets.wait_for_completion(id, timeout=3600)
# C) invent
est = c.datasets.invent(dataset_prompt="...", rows=1000, estimate=True); print(est.estimated_credits)
d = c.datasets.invent(dataset_prompt="...", rows=1000, name="k8s", training_type="instruction_dataset")  # poll c.datasets.get(d.id).status
c.datasets.download(id, file_format="jsonl").write_to_file("out.jsonl")   # parquet = tar.gz of shards
# D) dataset quality eval (adaptation quality, 0-10; NOT model eval)
ev = c.datasets.get_evaluation(id); ev.status, ev.quality.score_after
# E) AutoScientist
run = c.autoscientist.create(dataset_id=id, model="Qwen/Qwen3.5-4B", max_iterations=3, target_win_rate=0.7)  # all optional
run = c.autoscientist.wait_for_completion(run.id)        # backoff 10-60s, 4h default timeout; resumable; TrainingTimeout
print(run.status, run.best_win_rate, run.download_available)   # pending|running|succeeded|failed|cancelled; c.autoscientist.cancel(id)
with c.autoscientist.with_streaming_response.download(run.id) as r: r.stream_to_file("best.tgz")
```
Also: `autoscientist.list_models()`, `autoscientist.recommend_hyperparams(...)`, `idempotency_key=` on most create calls.

## 5. Training data format (`/autoscientist/run-on-non-adapted-data`, `/adaptive-data/select-columns`)
- SFT: columns **prompt + completion** (both required for raw). Raw = `processing_mode="raw"`, local file upload only (not HF/Kaggle URL),
  CSV/JSON/JSONL/Parquet. `column_mapping` at upload refers to ORIGINAL headers; do not call `adapt` after.
- Cells may be plain text OR JSON chat-turn arrays `[{"role","content"}]`. Adapt path also supports `chat` column (OpenAI messages; exclusive with prompt/completion/context), `context` list, `universal_prompt`.
- Raw datasets: `data_format="chat"` (default) or `"instruction"` on `create`. Optional reasoning-trace column for reasoning-capable models.
- DPO needs dataset prepared as `preference_pairs` via Adaptive Data/invent (raw can't); >=12,000 pairs. Skip.
- For us: prompt = text bundle, completion = JSON string `{"category":..,"root_cause":..,"fix":..}`.

## 6. How AutoScientist evaluates (`/autoscientist/interpreting-results`, `/overview`)
- Loop: optional data augmentation -> train (SFT, LoRA/full) -> evaluate -> adjust hyperparams; repeat to `target_win_rate` (default 0.7 small / 0.8 large; >0.5, <=1) or `max_iterations` (1-5, default 3).
- Metric = **pairwise win rate of adapted vs base model on "evaluations derived from your dataset"** (held-out data derived internally; LLM-judged [inferred]). Details/judge/split size **[not documented]**.
- **No documented way to supply our own eval set, metric, or held-out split. Win rate != category accuracy.** `best_win_rate` = best over iterations; "succeeded" can mean max_iterations reached.
- Also reports loss/eval-loss, LR, grad-norm curves. => Evaluate the downloaded adapter ourselves locally on `eval/` (accuracy on category) and compare to baseline.
- Hyperparams: leave default (`/autoscientist/recommended-hyperparameters`); override via `hyperparams={...}`, `train_on_inputs=false` masks prompt.

## 7. Invent a dataset (`/adaptive-data/invent-a-dataset`)
- Inputs: `dataset_prompt` (<=10,000 chars) and/or `domains`/`subdomains` (codes from `datasets.invent_domains()`; at least one of the three), `rows` (required, "plan's per-launch row limit", number not published; delivered count +/- slightly),
  `name`, `training_type` (`instruction_dataset` | `preference_pairs`), `translate`/`localize` (sample_rate 0.01-1), `estimate`, `idempotency_key` (<=255).
- No schema/column spec input: output is prompt/completion rows from a free-text description. Domain list is generic (medical, legal...); k8s likely not a domain -> use dataset_prompt only.
- Cost: only via `estimate=True` (`estimated_credits`). Quality of synthetic k8s logs unknown; exam must NOT come from this.

## 8. Limits
- Min rows: 1,000 SFT (see sec 2). Max rows: plan-dependent per-launch cap [number not published]. Adapt `max_rows` to subsample; Expand cap 100k per block; max_iterations 1-5; DPO 12k.
- Training context per model in sec 2 (long rows truncated, not rejected; Qwen3.5-4B/gemma-3-4b: 131072 SFT) -> k8s bundles fit.
- Run time: "hours" (`/runbooks/train-with-autoscientist`); client wait default 4h; queue time not in estimates.
- Concurrency / rate limits: **[not documented]**. Cancel with `autoscientist.cancel` (409 during SFT->DPO handoff).

## 9. Visualize
- **[not documented]** anywhere in docs/API. Only app UI charts for AutoScientist run: Training Winrates, loss, LR, grad norm (`/interpreting-results`). Treat as UI-only.

## Recommended plan for this project
1. Build own train set (>=1,000 rows, aim 2-3k) from lab cluster + public sources as `prompt`/`completion` JSONL; keep `eval/` exam separate and never uploaded.
2. Upload with `processing_mode="raw"` (no adaptation: keeps exact labels/JSON; avoids paying for rewriting and label drift). Skip Invent unless rows are short; if used, estimate first and keep it out of the exam.
3. Base model: `Qwen/Qwen3.5-4B` (small, Apache-2.0 base [verify licence], lora, 1k-row min). Fallback `google/gemma-3-4b-it` or `meta-llama/Llama-3.2-3B-Instruct` (also have full FT). Pin via `model=`; avoid <1B (0.8B) unless cost forces it.
4. Launch with `max_iterations=2` (or 3), no augmentation first. Check the credit quote in the app order summary before confirming (no SDK estimate); if quote is high, try Qwen3.5-0.8B/3B.
5. Budget guess (UNVERIFIED, docs give no number): one small SFT run is likely a fraction of 1,250 credits; adapt/invent estimates via `estimate=True` cost ~0 to check. Reserve >=50% for a second run. Do not use augmentation (adds credits, general rows add mixed data) unless below 1k rows.
6. Download `best.tgz`, extract, load base + LoRA with PEFT locally; run `eval/` for category accuracy and compare with zero-shot baseline. Do not rely on `best_win_rate` as the project metric (only report as secondary).
7. Release: merge adapter (`merge_and_unload`), push to HF manually (no auto-export) and Kaggle model upload; include base-model licence, adapter_config, eval results.
8. Ask user before any credit-spending call (adapt/invent/augment/create run); `estimate=True` calls are free.
