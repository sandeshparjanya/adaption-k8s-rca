# Scope (locked 2026-11-26)

## Task
Input: one failing pod's diagnostic bundle. Output: root-cause category + short explanation + fix.

## Input format (what the model sees)
Plain text, three sections, produced by `scripts/capture.sh`:
```
### POD
<kubectl get pod -o wide>  +  <status/containerStatuses summary from describe: state, reason, exit code, restarts>
### EVENTS
<kubectl get events for the pod, sorted by time, last 20>
### LOGS
<kubectl logs --tail=50 (and --previous if restarted); "(none)" if no container ever started>
```
Names (namespace, pod, image, app) are randomized in data so the model cannot shortcut on them.

## Output format (strict JSON, one object)
```json
{"category": "<one of the 15 labels>", "root_cause": "<1-2 sentences, cites the evidence>", "fix": "<concrete action, kubectl/YAML change>"}
```

## Categories (15)
| # | label | typical signal |
|---|-------|----------------|
| 1 | image_not_found | ErrImagePull/ImagePullBackOff, "not found"/"manifest unknown" (bad name/tag) |
| 2 | image_pull_auth | ImagePullBackOff, "unauthorized"/"pull access denied" (missing imagePullSecret) |
| 3 | oom_killed | lastState OOMKilled, exit 137 |
| 4 | app_crash_startup | CrashLoopBackOff, nonzero exit, app exception/bad config in logs |
| 5 | missing_config_ref | CreateContainerConfigError, configmap/secret/key not found |
| 6 | bad_command | RunContainerError/StartError, "executable file not found", exit 127/126 |
| 7 | liveness_probe_failure | "Liveness probe failed", container killed + restarted, app logs look healthy |
| 8 | readiness_probe_failure | Running, 0/1 Ready, "Readiness probe failed", no restarts |
| 9 | insufficient_resources | Pending, FailedScheduling "Insufficient cpu/memory" |
| 10 | scheduling_constraints | Pending, FailedScheduling: node selector/affinity mismatch or untolerated taint |
| 11 | volume_mount_failure | Pending/ContainerCreating, PVC unbound, FailedMount, missing volume source |
| 12 | permission_denied | runAsNonRoot violation, "permission denied", read-only filesystem |
| 13 | dependency_unreachable | CrashLoop, logs show connection refused/timeout/DNS failure to DB or service |
| 14 | init_container_failure | Init:Error / Init:CrashLoopBackOff, main container never starts |
| 15 | ephemeral_storage_eviction | Evicted / "ephemeral local storage usage exceeds" |

Hard pairs on purpose (need logs, not just status): 4 vs 13 vs 12, 1 vs 2, 7 vs 4, 9 vs 10.

## Scoring
- Primary: category accuracy (exact label) + macro-F1 over 15 classes.
- Secondary: JSON validity rate; fix quality by LLM judge (0-2) on a sample.
- Baseline: same base model, untrained, same prompt (label list given). Also report a larger general model for context.

## Exam (eval/)
- ~150 cases, ~10 per category, from REAL kind-lab captures only.
- Varied apps/images/names; at least 2 distinct manifests per category.
- Never used for training; training scenarios use different manifests/seeds than the exam.
