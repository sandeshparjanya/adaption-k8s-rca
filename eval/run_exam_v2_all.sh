#!/usr/bin/env bash
# Score all models on the hard held-out exam v2 (eval/exam_v2.jsonl). Resumable; run sequentially (CPU).
set -u
cd "$(dirname "$0")/.."
M=/root/models; A=$M/adapters
run() { # name model [adapter]
  python3 eval/run_baseline.py --exam eval/exam_v2.jsonl --out eval/preds_v2_$1.jsonl --backend hf --model $2 ${3:+--adapter $3} >> /tmp/examv2_$1.log 2>&1
  python3 eval/score.py --exam eval/exam_v2.jsonl --pred eval/preds_v2_$1.jsonl --out eval/report_v2_$1.md | sed -n 3,5p | sed "s/^/$1 /"
}
run base_2b $M/Qwen3.5-2B
run trained_2b_v1 $M/Qwen3.5-2B $A/k8s-rca-2b-text
run base_4b $M/Qwen3.5-4B
run trained_4b_v1 $M/Qwen3.5-4B $A/k8s-rca-4b-text
run trained_4b_v2 $M/Qwen3.5-4B $A/k8s-rca-4b-v2-text
