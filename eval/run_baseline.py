#!/usr/bin/env python3
"""Run a model over the exam prompts. Resumable (skips ids already in --out).
Usage:
  python3 eval/run_baseline.py --exam eval/exam.jsonl --out preds.jsonl --backend ollama --model qwen3:4b
  OPENAI_API_KEY=... OPENAI_BASE_URL=https://host/v1 python3 eval/run_baseline.py ... --backend openai --model NAME
  python3 eval/run_baseline.py ... --backend hf --model Qwen/Qwen3.5-4B [--adapter path/to/lora]
Output rows: {"id", "output"}."""
import argparse, json, os, sys, urllib.request


def post(url, payload, headers=None, timeout=600):
    req = urllib.request.Request(url, json.dumps(payload).encode(), {"Content-Type": "application/json", **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def make_gen(a):
    if a.backend == "ollama":
        url = a.base_url or "http://localhost:11434"
        def gen(prompt):
            r = post(url.rstrip("/") + "/api/chat", {"model": a.model, "stream": False, "format": "json",
                     "options": {"temperature": 0}, "messages": [{"role": "user", "content": prompt}]})
            return r["message"]["content"]
    elif a.backend == "openai":
        base = (a.base_url or os.environ.get("OPENAI_BASE_URL") or "https://api.openai.com/v1").rstrip("/")
        key = os.environ.get("OPENAI_API_KEY", "")
        def gen(prompt):
            r = post(base + "/chat/completions", {"model": a.model, "temperature": 0, "max_tokens": a.max_new_tokens,
                     "messages": [{"role": "user", "content": prompt}]}, {"Authorization": f"Bearer {key}"})
            return r["choices"][0]["message"]["content"]
    else:
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer
        tok = AutoTokenizer.from_pretrained(a.model)
        model = AutoModelForCausalLM.from_pretrained(a.model, torch_dtype="auto", device_map="auto")
        if a.adapter:
            from peft import PeftModel
            model = PeftModel.from_pretrained(model, a.adapter)
        model.eval()
        def gen(prompt):
            txt = tok.apply_chat_template([{"role": "user", "content": prompt}], tokenize=False, add_generation_prompt=True, enable_thinking=False)
            ids = tok(txt, return_tensors="pt").to(model.device)
            with torch.no_grad():
                out = model.generate(**ids, max_new_tokens=a.max_new_tokens, do_sample=False)
            return tok.decode(out[0][ids["input_ids"].shape[1]:], skip_special_tokens=True)
    return gen


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exam", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--backend", choices=["ollama", "openai", "hf"], required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--base-url")
    ap.add_argument("--adapter")
    ap.add_argument("--max-new-tokens", type=int, default=400)
    a = ap.parse_args()
    done = set()
    if os.path.exists(a.out):
        done = {str(json.loads(l).get("id")) for l in open(a.out) if l.strip()}
    gen = make_gen(a)
    with open(a.out, "a") as f:
        for i, l in enumerate(open(a.exam)):
            if not l.strip():
                continue
            e = json.loads(l)
            id_ = e.get("id", i)
            if str(id_) in done:
                continue
            try:
                out = gen(e["prompt"])
            except Exception as ex:
                print(f"[{id_}] error: {ex}", file=sys.stderr)
                out = ""
            f.write(json.dumps({"id": id_, "output": out}) + "\n"); f.flush()
            print(f"[{i}] done", file=sys.stderr)


if __name__ == "__main__":
    main()
