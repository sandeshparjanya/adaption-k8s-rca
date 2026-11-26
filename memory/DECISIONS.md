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
