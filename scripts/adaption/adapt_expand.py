"""Adapt the uploaded lab-train dataset and expand with 1500 similar rows (~17 credits, ~31 min).
Usage: ADAPTION_API_KEY=... python3 scripts/adaption/adapt_expand.py"""
from adaption import Adaption
c = Adaption()
DID = "91996a03-777d-4133-95e0-d5ef87a1e833"  # k8s-rca-lab-train-v1 (154 real rows)
CM = {"prompt": "prompt", "completion": "completion"}
print("estimate:", c.datasets.adapt(DID, column_mapping=CM, expand={"similar_rows": 1500}, estimate=True).estimated_credits_consumed)
print(c.datasets.adapt(DID, column_mapping=CM, expand={"similar_rows": 1500}))
