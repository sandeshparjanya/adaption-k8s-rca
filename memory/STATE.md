# STATE (read this first)

Phase: 0 - Setup (done) -> next: Phase 1 Scope lock
Updated: 2026-11-26

## Next actions
1. [user] Find hackathon deadline on HackCulture dashboard -> record in CONTEXT.md
2. [user] Screenshot Adaption pricing/cost per job + list of base models
3. [user] Tell hours/week available
4. [claude] Lock final scope: list of ~15 pod failure categories + output format
5. [claude->worker] Write lab scripts (kind cluster, break pods, capture logs)

## Blockers / unknowns
- Deadline unknown
- Adaption cost per Forge / Invent / AutoScientist run unknown
- Adaption API host + docs unknown (network to adaptionlabs.ai blocked in cloud sessions)
- Rotate the Adaption API key (was exposed in chat 2026-11-25)

## Phase plan (approx 6 focused sessions)
1. Scope lock + exam design
2. Lab + data collection scripts
3. Exam + scoring scripts, baseline score
4. Adaption: dataset gen + AutoScientist run (user clicks, Claude reviews)
5. Eval trained model, model card, README, publish scripts
6. Polish + submit
