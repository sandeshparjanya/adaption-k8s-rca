# DECISIONS (append-only; newest last)

- 2026-11-25: Domain = DevOps (user expertise; underrepresented vs medical/legal entries).
- 2026-11-25: Scope = Option A, Kubernetes pod failure -> root-cause category + fix. Chosen because auto-gradable (near multiple choice) and cheap to generate in a lab. Rejected: Dockerfile reviewer (B), Terraform misconfig (C), generic DevOps assistant (too broad, small gain).
- 2026-11-25: Pitch = small, self-hostable open model; logs never leave your network; beats larger general models on this task.
- 2026-11-25: Data = Invent a Dataset for bulk training data + real local-lab (kind) captures, at least for the exam set (credibility/originality).
- 2026-11-26: Memory system = CLAUDE.md (tiny) + memory/STATE.md read first; other memory files on demand.
- 2026-11-26: Delegate well-scoped tasks to `worker` subagent (Sonnet 5.5, medium effort).
- 2026-11-26: Scope locked in docs/SCOPE.md: 15 categories, 3-section text bundle input (POD/EVENTS/LOGS), strict JSON output {category, root_cause, fix}. Primary metric = category accuracy + macro-F1; baseline = untrained base model with same prompt.
- 2026-11-26: Exam = ~150 real kind-lab captures from `exam_*` scenario variants only; train uses other variants (no manifest overlap).
- 2026-11-26: Exam uses 2 exam_* variants per category (not 1) to meet >=2 manifests/category.
- 2026-11-26: Run lab in cloud session via single-node k3s (docker runtime + runc oomScoreAdj wrapper); scheduling scenarios adapted to single node (arch=arm64 selector instead of tainted worker).
- 2026-11-26: Planned base model Qwen/Qwen3.5-4B (LoRA, open licence, not gated). Fallback gemma-3-4b-it / Llama-3.2-3B.
- 2026-11-26: Eval is local (Adaption win-rate != our metric): download LoRA adapter, score eval/exam.jsonl with eval/score.py.
- 2026-11-27: Base model = Qwen/Qwen3.5-0.8B (user choice). 4B untrained (92%) reported as the larger-model comparison.
- 2026-11-27: Keep Adaption synthetic rows but relabel with gemma-4-31b-it into our 15 labels; real lab rows keep hand-written gold answers.
- 2026-11-28: Topped up weak classes with free lab captures before training (user chose 'add rows first').
- 2026-11-28: Base model switched 0.8B -> Qwen3.5-2B: app only lists Gemma3 4B, Qwen3 4B, Qwen3.5 2B/4B. Training free this month via voucher.
- 2026-11-28: 0.8B launch failed (model deprecated for finetuning). 2B is the smallest option; it is the showcase model.
- 2026-11-28: Win strategy (proposed, awaiting "go"): release 2B (headline: trained 2B vs base 4B 92%) + optional 4B (free via voucher);
  add 31B hosted reference; publish dataset + lab scripts; CLI `k8s-rca <pod>` + GGUF/Ollama; user does Visualize session for screenshots;
  risk: exam too easy -> optional harder exam slice from new lab scenarios.
- 2026-11-28: v2 targets the only v1 4B miss (insufficient ephemeral-storage at scheduling vs eviction) with new train-only scenarios; exam untouched (0 prompt overlap checked). Release model = 4B; 2B = small option.
- 2026-11-28: Release model = Qwen3.5-4B v2 adapter (100% on exam v1). Because exam v1 is saturated, add a harder, never-trained exam v2 before claiming results publicly.
- 2026-11-29: Release naming: HF Sandeshparjanya/k8s-rca-qwen3.5-{4b,2b,4b-GGUF} + dataset k8s-pod-failure-rca; Kaggle sandeshparjanya/k8s-rca (model) + k8s-pod-failure-rca (dataset). 8.4GB merged model not published (adapter + base reproduces it).
- 2026-11-29: No v3. Hackathon requirements met; Flux/Helm categories = future work. Pitch: GitOps prevents config errors; k8s-rca explains runtime failures in alerts/PRs.
