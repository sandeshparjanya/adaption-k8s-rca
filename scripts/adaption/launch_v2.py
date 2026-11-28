"""Upload train_v2 (raw, free) and launch AutoScientist on Qwen3.5-4B with the free-month voucher.
Usage: ADAPTION_API_KEY=... python3 scripts/adaption/launch_v2.py"""
import time
from adaption import Adaption
c = Adaption()
ds = c.datasets.upload_file('data/adaption/train_v2_upload.jsonl', processing_mode='raw',
                            column_mapping={'prompt': 'prompt', 'completion': 'completion'}, name='k8s-rca-train-v2-1667')
did = getattr(ds, 'dataset_id', None) or ds.id
print('dataset', did)
for _ in range(60):
    st = c.datasets.get(did); s = str(getattr(st, 'status', ''))
    if 'ready' in s.lower() or 'complete' in s.lower() or 'succeed' in s.lower(): break
    time.sleep(10)
print('dataset status', s)
run = c.autoscientist.create(dataset_id=did, model='Qwen/Qwen3.5-4B', training_method='instruction',
                             column_mapping={'prompt': 'original_prompt', 'completion': 'original_completion'},
                             max_iterations=3, voucher='AdaptYourWorld')
print('run', run.id, run.status)
