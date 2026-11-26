# adaption-k8s-rca

Hackathon entry (Adaption "Adaptive Intelligence Challenge"): a small open model that reads Kubernetes pod failure info (status, events, logs) and returns root-cause category + fix. Must beat a baseline, release open weights on Hugging Face + Kaggle.

## Cold start (keep token use low)
1. Read `memory/STATE.md` ONLY. It says what to do next.
2. Open other memory files only when the task needs them:
   - `memory/CONTEXT.md`: hackathon rules, judging, budget, user profile
   - `memory/DECISIONS.md`: why things are the way they are
   - `memory/LOG.md`: past session history (rarely needed)
3. Do not re-explain the project to the user or re-litigate decisions in DECISIONS.md.

## End of every session (mandatory)
- Update `memory/STATE.md` (phase, next actions, blockers). Keep it under ~40 lines.
- Append 1-3 lines to `memory/LOG.md`.
- Add new decisions to `memory/DECISIONS.md`.
- Commit and push.

## Delegation
- Default: delegate well-scoped work (writing scripts, generating/cleaning data, docs drafts, boilerplate, searches) to the `worker` subagent (Sonnet 5.5, medium effort).
- Keep in the main session: planning, decisions, reviewing worker output, anything touching credits or publishing.
- Give the worker a self-contained brief: goal, files, constraints, done criteria.

## Rules
- Never commit secrets (API keys, HF/Kaggle tokens). Use env vars / `.env` (gitignored).
- No employer/production data. Data comes from a local lab cluster, public sources, or Invent a Dataset.
- Exam (test set) in `eval/` must never leak into training data.
- Ask the user before any action that spends Adaption credits or publishes anything.
- User has limited time and quota: be brief, batch questions, prefer scripts the user runs over long chats.
