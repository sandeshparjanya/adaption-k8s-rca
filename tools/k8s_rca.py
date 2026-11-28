#!/usr/bin/env python3
"""k8s-rca: diagnose a failing pod with the fine-tuned RCA model (runs locally).
Usage: python3 tools/k8s_rca.py <pod> [-n ns] [--context ctx] [--backend ollama|openai|hf]
         [--model M] [--adapter PATH] [--base-url URL] [--json] [--bundle-file FILE]
Exit codes: 0 ok, 2 model output was not valid JSON, 1 other error (kubectl, backend)."""
import argparse, json, os, re, subprocess, sys
from types import SimpleNamespace

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.join(ROOT, "eval"))
from prompt import LABELS, build_prompt  # noqa: E402  (training prompt, unchanged)

CAPTURE = os.path.join(ROOT, "scripts", "lab", "capture.sh")


def capture_bundle(pod, ns, context=None):
    """Reuse scripts/lab/capture.sh (needs kubectl + bash); context via KUBE_CONTEXT."""
    env = dict(os.environ)
    if context:
        env["KUBE_CONTEXT"] = context
    p = subprocess.run(["bash", CAPTURE, ns, pod], capture_output=True, text=True, env=env)
    if p.returncode != 0:
        raise RuntimeError(f"kubectl capture failed: {p.stderr.strip() or 'exit %d' % p.returncode}")
    return p.stdout


def extract_json(text):
    """Return the first JSON object with a 'category' key found in text, else None."""
    text = re.sub(r"<think>.*?</think>", "", text or "", flags=re.S)
    dec, i = json.JSONDecoder(), 0
    while (i := text.find("{", i)) != -1:
        try:
            obj, end = dec.raw_decode(text, i)
            if isinstance(obj, dict) and "category" in obj:
                return obj
            i += 1
        except ValueError:
            i += 1
    return None


def make_gen(a):
    if a.backend == "echo":  # hidden stub for tests/demos: no model needed
        return lambda prompt: json.dumps({"category": "bad_command", "root_cause": "stub backend (no model run).",
                                          "fix": "n/a"})
    from run_baseline import make_gen as mg  # lazy: hf deps only imported if used
    return mg(SimpleNamespace(backend=a.backend, model=a.model, base_url=a.base_url,
                              adapter=a.adapter, max_new_tokens=400))


def main(argv=None):
    ap = argparse.ArgumentParser(prog="k8s-rca", description="Diagnose a failing pod with a local model.")
    ap.add_argument("pod", nargs="?", help="pod name (ignored with --bundle-file)")
    ap.add_argument("-n", "--namespace", default="default")
    ap.add_argument("--context", help="kubectl context")
    ap.add_argument("--backend", choices=["ollama", "openai", "hf", "echo"], default="ollama")
    ap.add_argument("--model", default=os.environ.get("K8S_RCA_MODEL", "k8s-rca"))
    ap.add_argument("--adapter", help="PEFT LoRA adapter path (hf backend)")
    ap.add_argument("--base-url")
    ap.add_argument("--json", action="store_true", help="print raw JSON")
    ap.add_argument("--bundle-file", help="read bundle from file instead of kubectl")
    a = ap.parse_args(argv)
    try:
        if a.bundle_file:
            bundle = open(a.bundle_file).read()
        else:
            if not a.pod:
                ap.error("pod is required unless --bundle-file is given")
            bundle = capture_bundle(a.pod, a.namespace, a.context)
        raw = make_gen(a)(build_prompt(bundle))
    except Exception as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    obj = extract_json(raw)
    if obj is None:
        print(raw)
        print("error: model output was not valid JSON", file=sys.stderr)
        return 2
    if a.json:
        print(json.dumps(obj, indent=2))
    else:
        cat = obj.get("category", "?")
        note = "" if cat in LABELS else "  (not a known category)"
        print(f"Category:   {cat}{note}\nRoot cause: {obj.get('root_cause', '')}\nFix:        {obj.get('fix', '')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
