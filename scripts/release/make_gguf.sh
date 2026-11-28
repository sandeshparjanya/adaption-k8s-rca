#!/usr/bin/env bash
# Merge adapter -> GGUF bf16 -> Q4_K_M. Needs a llama.cpp checkout+build at $LLAMA (default /root/llama.cpp).
# Usage: scripts/release/make_gguf.sh BASE_DIR ADAPTER_DIR OUT_PREFIX
set -euo pipefail
BASE=$1; ADAPTER=$2; OUT=$3; LLAMA=${LLAMA:-/root/llama.cpp}
python3 "$(dirname "$0")/merge_adapter.py" "$BASE" "$ADAPTER" "$OUT-merged"
for f in merges.txt vocab.json preprocessor_config.json video_preprocessor_config.json LICENSE; do cp -n "$BASE/$f" "$OUT-merged/" 2>/dev/null || true; done
PYTHONPATH=$LLAMA/gguf-py python3 $LLAMA/convert_hf_to_gguf.py "$OUT-merged" --outtype bf16 --outfile "$OUT-bf16.gguf"
$LLAMA/build/bin/llama-quantize "$OUT-bf16.gguf" "$OUT-Q4_K_M.gguf" Q4_K_M
