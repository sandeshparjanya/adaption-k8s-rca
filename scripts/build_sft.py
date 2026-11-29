#!/usr/bin/env python3
"""Build SFT jsonl from lab captures.
Usage: python3 scripts/build_sft.py --raw data/lab_raw --out data/sft/lab_train.jsonl
Refuses paths under eval/ and any exam_* variant (exam data must never reach training)."""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gold import captures, make_row, load_answers
import json


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    parts = os.path.abspath(a.raw).split(os.sep)
    if "eval" in parts or "eval" in os.path.normpath(a.raw).split(os.sep):
        sys.exit("refusing: --raw is under eval/ (exam data must not be used for training)")
    answers = load_answers()
    rows = []
    for cat, var, path in captures(a.raw):
        if var.startswith("exam_"):
            sys.exit(f"refusing: exam variant {var} found in training input")
        rows.append(make_row(cat, var, path, answers))
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    print(f"wrote {len(rows)} rows to {a.out}")


if __name__ == "__main__":
    main()
