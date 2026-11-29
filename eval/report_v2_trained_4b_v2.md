# Exam report

- n = 57
- JSON validity: 100.0% (57/57)
- Category accuracy: 100.0% (57/57)
- Macro-F1 (15 classes with support): 1.000

## Per-class

| label | P | R | F1 | support |
|---|---|---|---|---|
| image_not_found | 1.00 | 1.00 | 1.00 | 4 |
| image_pull_auth | 1.00 | 1.00 | 1.00 | 4 |
| oom_killed | 1.00 | 1.00 | 1.00 | 4 |
| app_crash_startup | 1.00 | 1.00 | 1.00 | 3 |
| missing_config_ref | 1.00 | 1.00 | 1.00 | 4 |
| bad_command | 1.00 | 1.00 | 1.00 | 4 |
| liveness_probe_failure | 1.00 | 1.00 | 1.00 | 4 |
| readiness_probe_failure | 1.00 | 1.00 | 1.00 | 4 |
| insufficient_resources | 1.00 | 1.00 | 1.00 | 4 |
| scheduling_constraints | 1.00 | 1.00 | 1.00 | 4 |
| volume_mount_failure | 1.00 | 1.00 | 1.00 | 4 |
| permission_denied | 1.00 | 1.00 | 1.00 | 4 |
| dependency_unreachable | 1.00 | 1.00 | 1.00 | 2 |
| init_container_failure | 1.00 | 1.00 | 1.00 | 4 |
| ephemeral_storage_eviction | 1.00 | 1.00 | 1.00 | 4 |

## Confusion matrix (rows = gold, cols = predicted)

| gold \ pred | image_not_found | image_pull_auth | oom_killed | app_crash_startup | missing_config_ref | bad_command | liveness_probe_failure | readiness_probe_failure | insufficient_resources | scheduling_constraints | volume_mount_failure | permission_denied | dependency_unreachable | init_container_failure | ephemeral_storage_eviction | UNKNOWN | INVALID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| image_not_found | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| image_pull_auth | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| oom_killed | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| app_crash_startup | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| missing_config_ref | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| bad_command | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| liveness_probe_failure | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| readiness_probe_failure | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| insufficient_resources | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| scheduling_constraints | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| volume_mount_failure | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| permission_denied | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| dependency_unreachable | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| init_container_failure | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 0 |
| ephemeral_storage_eviction | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
