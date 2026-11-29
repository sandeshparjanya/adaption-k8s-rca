# Exam report

- n = 150
- JSON validity: 98.7% (148/150)
- Category accuracy: 92.0% (138/150)
- Macro-F1 (15 classes with support): 0.922

## Per-class

| label | P | R | F1 | support |
|---|---|---|---|---|
| image_not_found | 1.00 | 1.00 | 1.00 | 10 |
| image_pull_auth | 1.00 | 1.00 | 1.00 | 10 |
| oom_killed | 1.00 | 0.90 | 0.95 | 10 |
| app_crash_startup | 0.64 | 0.90 | 0.75 | 10 |
| missing_config_ref | 1.00 | 1.00 | 1.00 | 10 |
| bad_command | 1.00 | 1.00 | 1.00 | 10 |
| liveness_probe_failure | 1.00 | 1.00 | 1.00 | 10 |
| readiness_probe_failure | 1.00 | 1.00 | 1.00 | 10 |
| insufficient_resources | 1.00 | 0.50 | 0.67 | 10 |
| scheduling_constraints | 1.00 | 1.00 | 1.00 | 10 |
| volume_mount_failure | 1.00 | 1.00 | 1.00 | 10 |
| permission_denied | 1.00 | 0.50 | 0.67 | 10 |
| dependency_unreachable | 1.00 | 1.00 | 1.00 | 10 |
| init_container_failure | 1.00 | 1.00 | 1.00 | 10 |
| ephemeral_storage_eviction | 0.67 | 1.00 | 0.80 | 10 |

## Confusion matrix (rows = gold, cols = predicted)

| gold \ pred | image_not_found | image_pull_auth | oom_killed | app_crash_startup | missing_config_ref | bad_command | liveness_probe_failure | readiness_probe_failure | insufficient_resources | scheduling_constraints | volume_mount_failure | permission_denied | dependency_unreachable | init_container_failure | ephemeral_storage_eviction | UNKNOWN | INVALID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| image_not_found | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| image_pull_auth | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| oom_killed | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| app_crash_startup | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| missing_config_ref | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| bad_command | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| liveness_probe_failure | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| readiness_probe_failure | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| insufficient_resources | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 |
| scheduling_constraints | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| volume_mount_failure | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| permission_denied | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| dependency_unreachable | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 |
| init_container_failure | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 |
| ephemeral_storage_eviction | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 |
