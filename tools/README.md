# k8s-rca

CLI that diagnoses a failing Kubernetes pod with our fine-tuned small model. It collects the same
diagnostic bundle used in training (pod status, events, logs via `scripts/lab/capture.sh`), builds the
training prompt (`scripts/prompt.py`), and prints the root-cause category, root cause and fix.

## Install
Needs python3, bash and kubectl. Backends: `ollama` and `openai` use only the stdlib; `hf` needs
`pip install torch transformers peft`. Run from a repo checkout: `python3 tools/k8s_rca.py ...`
(optionally `alias k8s-rca='python3 /path/to/repo/tools/k8s_rca.py'`).

## Usage
```bash
# Ollama (model imported locally, e.g. `ollama create k8s-rca -f Modelfile`)
k8s-rca my-pod -n prod --context my-ctx --backend ollama --model k8s-rca

# HF base model + LoRA adapter
k8s-rca my-pod -n prod --backend hf --model Qwen/Qwen3.5-4B --adapter ./adapter

# OpenAI-compatible server (llama.cpp, vLLM, ...); key via OPENAI_API_KEY
k8s-rca my-pod --backend openai --base-url http://localhost:8000/v1 --model k8s-rca

# Offline: diagnose a saved bundle (no kubectl); --json prints raw JSON
k8s-rca --bundle-file bundle.txt --backend ollama --model k8s-rca --json
```
Exit codes: 0 ok, 1 error (kubectl/backend), 2 model output was not valid JSON (raw text is printed).

## Tests
`python3 -m pytest tools/` (uses a stub backend; no model or cluster needed).

## Privacy
Everything runs on your machine: kubectl output and logs go only to the local model
(Ollama/HF in-process, or the base URL you give). Nothing is sent to any hosted service unless you
point `--base-url` at one. Review logs for secrets before sharing outputs.
