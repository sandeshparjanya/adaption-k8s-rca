"""Merge real lab rows (gold answers) + relabeled Adaption synthetic rows into the final SFT file.
Usage: python3 scripts/build_final_sft.py [--out data/sft/train_v1.jsonl]"""
import argparse, collections, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from prompt import build_prompt, LABELS
ap = argparse.ArgumentParser(); ap.add_argument('--out', default='data/sft/train_v1.jsonl'); a = ap.parse_args()
out, cnt = [], collections.Counter()
LAB = [f for f in ('data/sft/lab_train.jsonl', 'data/sft/lab_r3.jsonl', 'data/sft/lab_r4.jsonl') if os.path.exists(f)]
for l in (l for f in LAB for l in open(f)):
    r = json.loads(l); assert not r['variant'].startswith('exam_')
    out.append({'prompt': r['prompt'], 'completion': r['completion'], 'source': 'lab', 'category': r['category']})
for l in open('data/adaption/relabeled_v1.jsonl'):
    r = json.loads(l)
    if r['category'] not in LABELS or not r['root_cause'] or not r['fix']: cnt['dropped'] += 1; continue
    comp = json.dumps({'category': r['category'], 'root_cause': r['root_cause'], 'fix': r['fix']})
    out.append({'prompt': build_prompt(r['bundle']), 'completion': comp, 'source': 'adaption_similar', 'category': r['category']})
with open(a.out, 'w') as f:
    for r in out: f.write(json.dumps(r) + '\n')
print('rows', len(out), dict(cnt)); print(sorted(collections.Counter(r['category'] for r in out).items(), key=lambda x: -x[1]))
