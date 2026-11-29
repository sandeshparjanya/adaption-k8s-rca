#!/usr/bin/env python3
"""Score predictions against the exam.
Usage: python3 eval/score.py --exam eval/exam.jsonl --pred preds.jsonl [--out report.md]
preds rows: {"id": ..., "output": raw model text} (id optional -> row index is used)."""
import argparse, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from prompt import LABELS


def parse(text):
    """Return dict or None. Strips code fences, falls back to first balanced {...}."""
    if not isinstance(text, str):
        return None
    t = re.sub(r"```(?:json)?", "", text).strip()
    try:
        o = json.loads(t)
        return o if isinstance(o, dict) else None
    except Exception:
        pass
    dec = json.JSONDecoder()
    for m in re.finditer(r"\{", t):
        try:
            o, _ = dec.raw_decode(t[m.start():])
            if isinstance(o, dict):
                return o
        except Exception:
            continue
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exam", required=True)
    ap.add_argument("--pred", required=True)
    ap.add_argument("--out")
    a = ap.parse_args()
    exam = [json.loads(l) for l in open(a.exam) if l.strip()]
    preds = {}
    for i, l in enumerate(open(a.pred)):
        if l.strip():
            r = json.loads(l)
            preds[str(r.get("id", i))] = r.get("output", "")
    n = len(exam)
    valid = correct = 0
    conf = {}
    gold_l, pred_l = [], []
    for i, e in enumerate(exam):
        out = preds.get(str(e.get("id", i)), preds.get(str(i)))
        o = parse(out) if out is not None else None
        gold = e["category"]
        p = "INVALID"
        if o is not None:
            valid += 1
            c = o.get("category")
            p = c if c in LABELS else "UNKNOWN"
        correct += p == gold
        conf[(gold, p)] = conf.get((gold, p), 0) + 1
        gold_l.append(gold); pred_l.append(p)
    rows, f1s = [], []
    for l in LABELS:
        tp = conf.get((l, l), 0)
        fp = sum(1 for g, p in zip(gold_l, pred_l) if p == l and g != l)
        fn = sum(1 for g, p in zip(gold_l, pred_l) if g == l and p != l)
        pr = tp / (tp + fp) if tp + fp else 0.0
        rc = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * pr * rc / (pr + rc) if pr + rc else 0.0
        sup = sum(1 for g in gold_l if g == l)
        if sup:
            f1s.append(f1)
        rows.append((l, pr, rc, f1, sup))
    cols = LABELS + ["UNKNOWN", "INVALID"]
    md = [f"# Exam report", "", f"- n = {n}", f"- JSON validity: {valid/n:.1%} ({valid}/{n})",
          f"- Category accuracy: {correct/n:.1%} ({correct}/{n})",
          f"- Macro-F1 ({len(f1s)} classes with support): {sum(f1s)/max(len(f1s),1):.3f}", "",
          "## Per-class", "", "| label | P | R | F1 | support |", "|---|---|---|---|---|"]
    md += [f"| {l} | {p:.2f} | {r:.2f} | {f:.2f} | {s} |" for l, p, r, f, s in rows]
    md += ["", "## Confusion matrix (rows = gold, cols = predicted)", "",
           "| gold \\ pred | " + " | ".join(cols) + " |", "|---" * (len(cols) + 1) + "|"]
    for g in LABELS:
        md.append(f"| {g} | " + " | ".join(str(conf.get((g, c), 0)) for c in cols) + " |")
    text = "\n".join(md) + "\n"
    print(text)
    if a.out:
        open(a.out, "w").write(text)


if __name__ == "__main__":
    main()
