# LOG (append-only, 1-3 lines per session)

- 2026-11-25: Explored hackathon, chose DevOps / K8s pod RCA scope, credit budget, time plan.
- 2026-11-26: Created repo skeleton + memory system + worker subagent.
- 2026-11-26: Locked scope (docs/SCOPE.md); worker wrote kind lab scripts + 60 scenarios (unrun).
- 2026-11-26: Lab moved to cloud k3s (kind nested fails); 31 train captures; exam capture started; scoring/dataset tooling; Adaption docs summarized.
- 2026-11-27: Exam 150 done; baselines Qwen3.5-4B 92.0%, Qwen3.5-0.8B 15.3%; Adaption key set up (proxy-injected), SDK verified.
- 2026-11-27: Uploaded 154 real train rows to Adaption; estimates done; user approved 17cr adapt+expand; launch blocked by auto-mode.
- 2026-11-27: Launched adapt+expand (17 credits) -> dataset 3e47eb72-2d84-45f9-b6e5-bfb3580db7a5.
- 2026-11-27: Adaption 'similar' rows came back with invented labels; relabeling into our schema via Responses API (user approved).
- 2026-11-27: relabel done (1497/1500), built data/sft/train_v1.jsonl 1537 rows. Waiting on user OK for AutoScientist.
- 2026-11-28: added 66 lab captures (init_container_failure, bad_command; 8 new train-only scenarios). train_v1 = 1603 rows.
- 2026-11-28: uploaded train_v1 raw to Adaption (f86affd6...). No API price estimate; user to read quote in app.
- 2026-11-28: AutoScientist run 93726cc6 on Qwen3.5-2B started by user in app, 0 credits (voucher AdaptYourWorld). 2B baseline running.
- 2026-11-28: launched 4B run 9c1591a0 via API (voucher, 0 credits; balance still 982.9).
- 2026-11-28: worker built tools/k8s_rca.py CLI (3 tests pass, stub-only).
- 2026-11-28: 2B baseline 72.0%. 2B AutoScientist run succeeded (win-rate 0.845). Scoring trained adapter.
- 2026-11-28: first trained-2B score was invalid (adapter keys mismatch -> identical to base). Fixed keys, re-scoring. 4B run done (win 0.553).
- 2026-11-28: trained 2B = 92.0% acc / F1 0.922 (base 2B 72.0%, base 4B 92.0%/0.896).
- 2026-11-28: Trained 4B scored 97.3% / F1 0.972 / JSON 100% (vs base 4B 92.0%, trained 2B 92.0%).
