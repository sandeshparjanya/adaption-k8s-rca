"""Merge a LoRA adapter (original Adaption keys, model.language_model.*) into the full Qwen3.5 model.
Usage: python3 scripts/release/merge_adapter.py BASE_DIR ADAPTER_DIR OUT_DIR"""
import sys, torch
from transformers import AutoModelForImageTextToText, AutoProcessor, AutoTokenizer
from peft import PeftModel
base, adapter, out = sys.argv[1:4]
m = AutoModelForImageTextToText.from_pretrained(base, torch_dtype=torch.bfloat16, low_cpu_mem_usage=True)
before = {k: v.clone() for k, v in m.state_dict().items() if 'language_model.layers.0.mlp' in k}
m = PeftModel.from_pretrained(m, adapter).merge_and_unload()
after = {k: v for k, v in m.state_dict().items() if k in before}
changed = sum(not torch.equal(before[k], after[k]) for k in before)
print(f'layer-0 text MLP tensors changed by merge: {changed}/{len(before)}')
assert changed > 0, 'adapter did not apply (key mismatch?)'
m.save_pretrained(out, safe_serialization=True, max_shard_size='4GB')
for C in (AutoProcessor, AutoTokenizer):
    try: C.from_pretrained(base).save_pretrained(out)
    except Exception as e: print('skip', C.__name__, e)
print('saved', out)
