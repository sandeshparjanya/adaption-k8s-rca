"""Relabel Adaption 'similar' rows into our 15-label schema via the Adaption Responses API.
Usage: ADAPTION_API_KEY=... python3 scripts/adaption/relabel.py [--limit N] [--model gemma-4-31b-it]
Writes data/adaption/relabeled_v1.jsonl (resumable). Rows that fit no label are kept with category 'none' (filtered later)."""
import argparse, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from prompt import SYSTEM_PROMPT, LABELS
from adaption import Adaption

ap = argparse.ArgumentParser(); ap.add_argument('--limit', type=int); ap.add_argument('--model', default='gemma-4-31b-it')
ap.add_argument('--src', default='data/adaption/adapted_v1.jsonl'); ap.add_argument('--out', default='data/adaption/relabeled_v1.jsonl')
a = ap.parse_args()
c = Adaption()
EXTRA = ("\n\nIf the bundle clearly fits none of the categories, use category \"none\". "
         "root_cause must cite evidence from the bundle; fix must be concrete (kubectl or YAML change).")

def bundle(p):
    m = re.search(r'=== DIAGNOSTIC BUNDLE ===\s*(.*?)(?:=== END BUNDLE ===|$)', p, re.S)
    return (m.group(1) if m else p).strip()

rows = [json.loads(l) for l in open(a.src)]
todo = [(i, r) for i, r in enumerate(rows) if r.get('expand_row_source') == 'similar']
done = set()
if os.path.exists(a.out):
    done = {json.loads(l)['src_idx'] for l in open(a.out)}
todo = [t for t in todo if t[0] not in done][:a.limit]

def work(t):
    i, r = t; b = bundle(r['prompt'])
    try:
        resp = c.responses.create(model=a.model, instructions=SYSTEM_PROMPT + EXTRA, input=b)
        txt = resp.output_text
        obj = json.loads(re.search(r'\{.*\}', txt, re.S).group(0))
        cat = obj.get('category')
        if cat not in LABELS: cat = 'none'
        return {'src_idx': i, 'bundle': b, 'category': cat, 'root_cause': obj.get('root_cause', ''), 'fix': obj.get('fix', ''),
                'orig_category': r.get('enhanced_completion', '')[:200], 'usage': str(getattr(resp, 'usage', ''))[:200]}
    except Exception as e:
        print('ERR', i, type(e).__name__, str(e)[:200], file=sys.stderr); return None

with open(a.out, 'a') as f, ThreadPoolExecutor(8) as ex:
    n = 0
    for res in ex.map(work, todo):
        if res: f.write(json.dumps(res) + '\n'); f.flush(); n += 1
print('relabeled', n, 'of', len(todo))
