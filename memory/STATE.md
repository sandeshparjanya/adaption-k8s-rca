# STATE (read this first)

Phase: 2 - Lab + data collection (scripts written, not yet run)
Updated: 2026-11-26

## Done
- Scope locked: docs/SCOPE.md (15 categories, input/output format, scoring, exam design)
- Lab scripts: scripts/lab/ (setup.sh, run.sh, capture.sh, 60 scenarios = 2 train + 2 exam per category). Syntax-checked only, never run on a real cluster.

## Next actions
1. [user] On laptop: `bash scripts/lab/setup.sh` then `bash scripts/lab/run.sh --repeats 1` (~30 min). Commit data/lab_raw/ or paste failures.
2. [user] Then `bash scripts/lab/run.sh --exam --repeats 3` -> eval/raw (~150 target needs repeats ~5)
3. [claude] Review captures: check each category's signal is present; fix flaky scenarios (see risks)
4. [claude->worker] Write eval/score.py + baseline runner (base model via HF/ollama)
5. [user] Still owed: deadline, Adaption cost/job + base model list, hours/week, rotate API key

## Known risks in lab scenarios (verify on first run)
- ephemeral_storage_eviction may exceed 150s wait (raise WAIT_TIMEOUT)
- dependency_unreachable/http_timeout may give "refused" instead of timeout (still valid label)
- image_pull_auth/dockerhub_private may read like image_not_found (realistic; keep unless confusing)
- Docker Hub anonymous rate limit on first run

## Blockers / unknowns
- Deadline unknown; Adaption cost per run unknown; Adaption API docs unreachable from cloud

## Phase plan
1. Scope lock (done) 2. Lab + data (now) 3. Exam + scoring + baseline 4. Adaption dataset gen + training 5. Eval, model card, publish 6. Polish + submit
