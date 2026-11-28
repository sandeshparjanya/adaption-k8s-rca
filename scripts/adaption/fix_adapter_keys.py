"""Adaption AutoScientist LoRA adapters for Qwen3.5 are trained on the multimodal
Qwen3_5ForConditionalGeneration (keys under model.language_model.*). Loading the text-only
model with AutoModelForCausalLM expects model.layers.*, so PEFT silently drops every LoRA weight.
This rewrites the keys so the adapter applies to the text model.
Usage: python3 scripts/adaption/fix_adapter_keys.py <adapter_dir> <out_dir>
Note: the AutoScientist download is a zstd tar (despite .tgz): tar --zstd -xf file.tgz"""
import os, shutil, sys
from safetensors.torch import load_file, save_file
src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
for f in os.listdir(src):
    if f != 'adapter_model.safetensors' and os.path.isfile(os.path.join(src, f)):
        shutil.copy(os.path.join(src, f), dst)
d = load_file(os.path.join(src, 'adapter_model.safetensors'))
n = {k.replace('base_model.model.model.language_model.', 'base_model.model.model.'): v for k, v in d.items()}
save_file(n, os.path.join(dst, 'adapter_model.safetensors'), metadata={'format': 'pt'})
print(f'rewrote {sum(k != k2 for k, k2 in zip(d, n))}/{len(d)} keys -> {dst}')
