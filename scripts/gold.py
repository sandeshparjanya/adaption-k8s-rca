"""Shared helpers: load captures + gold answers, fill placeholders. Imported by build_sft.py and eval/build_exam.py."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prompt import build_prompt, LABELS

ANSWERS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lab", "answers.json")


def load_answers():
    with open(ANSWERS) as f:
        return json.load(f)


def pod_name(bundle):
    m = re.search(r"### POD\s*\n[^\n]*\n(\S+)", bundle)
    return m.group(1) if m else "<pod>"


def image_name(bundle):
    for pat in (r'Pulling image "([^"]+)"', r'Failed to pull image "([^"]+)"', r'reference "([^"]+)"'):
        m = re.search(pat, bundle)
        if m:
            return m.group(1)
    return "<image>"


def fill(text, bundle):
    return text.replace("{pod}", pod_name(bundle)).replace("{image}", image_name(bundle))


def captures(raw_dir):
    """Yield (category, variant, path) using labels.jsonl if present, else directory layout."""
    lab = os.path.join(raw_dir, "labels.jsonl")
    if os.path.exists(lab):
        for line in open(lab):
            if line.strip():
                r = json.loads(line)
                yield r["category"], r["variant"], os.path.join(raw_dir, r["file"])
    else:
        for cat in sorted(os.listdir(raw_dir)):
            d = os.path.join(raw_dir, cat)
            if os.path.isdir(d):
                for fn in sorted(os.listdir(d)):
                    if fn.endswith(".txt"):
                        yield cat, re.sub(r"-\d+\.txt$", "", fn), os.path.join(d, fn)


def make_row(category, variant, path, answers):
    key = f"{category}/{variant}"
    if key not in answers:
        raise KeyError(f"no gold answer for {key}")
    bundle = open(path).read()
    a = answers[key]
    comp = {"category": category, "root_cause": fill(a["root_cause"], bundle), "fix": fill(a["fix"], bundle)}
    return {"prompt": build_prompt(bundle), "completion": json.dumps(comp), "category": category, "variant": variant}
