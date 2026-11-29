#!/usr/bin/env python3
"""Build the exam jsonl (with gold) from exam captures.
Usage: python3 eval/build_exam.py --raw eval/raw --out eval/exam.jsonl
Rows: {id, prompt, completion (gold JSON), category, variant}. Only exam_* variants accepted."""
import argparse, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from gold import captures, make_row, load_answers


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    answers = load_answers()
    rows = []
    for cat, var, path in captures(a.raw):
        if not var.startswith("exam_"):
            sys.exit(f"refusing: non-exam variant {var} in exam input")
        r = make_row(cat, var, path, answers)
        r = {"id": os.path.relpath(path, a.raw), **r}
        rows.append(r)
    with open(a.out, "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    print(f"wrote {len(rows)} exam rows to {a.out}")


if __name__ == "__main__":
    main()
