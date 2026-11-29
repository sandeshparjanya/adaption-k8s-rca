from huggingface_hub import HfApi
api = HfApi(token="hf_proxyinjected0000000000000000000000")
U = "Sandeshparjanya"
jobs = [("k8s-rca-qwen3.5-4b", "model", "/root/stage/m4b"),
        ("k8s-rca-qwen3.5-2b", "model", "/root/stage/m2b"),
        ("k8s-pod-failure-rca", "dataset", "/root/stage/ds"),
        ("k8s-rca-qwen3.5-4b-GGUF", "model", "/root/stage/gguf")]
for name, typ, folder in jobs:
    rid = f"{U}/{name}"
    api.create_repo(rid, repo_type=typ, private=False, exist_ok=True)
    api.upload_folder(repo_id=rid, repo_type=typ, folder_path=folder, commit_message="k8s-rca release")
    print("uploaded", typ, rid, flush=True)
