# Exam report

- n = 150
- JSON validity: 99.3% (149/150)
- Category accuracy: 92.0% (138/150)
- Macro-F1 (15 classes with support): 0.896

## Per-class

| label | P | R | F1 | support |
|---|---|---|---|---|
| image_not_found | 1.00 | 1.00 | 1.00 | 10 |
| image_pull_auth | 1.00 | 1.00 | 1.00 | 10 |
| oom_killed | 1.00 | 1.00 | 1.00 | 10 |
| app_crash_startup | 1.00 | 0.90 | 0.95 | 10 |
| missing_config_ref | 0.71 | 1.00 | 0.83 | 10 |
| bad_command | 0.83 | 1.00 | 0.91 | 10 |
| liveness_probe_failure | 1.00 | 1.00 | 1.00 | 10 |
| readiness_probe_failure | 1.00 | 1.00 | 1.00 | 10 |
| insufficient_resources | 1.00 | 1.00 | 1.00 | 10 |
| scheduling_constraints | 1.00 | 1.00 | 1.00 | 10 |
| volume_mount_failure | 1.00 | 1.00 | 1.00 | 10 |
| permission_denied | 1.00 | 0.90 | 0.95 | 10 |
| dependency_unreachable | 0.67 | 1.00 | 0.80 | 10 |
| init_container_failure | 0.00 | 0.00 | 0.00 | 10 |
| ephemeral_storage_eviction | 1.00 | 1.00 | 1.00 | 10 |

## Confusion matrix (rows = gold, cols = predicted)

| gold \ pred | image_not_found | image_pull_auth | oom_killed | app_crash_startup | missing_config_ref | bad_command | liveness_probe_failure | readiness_probe_failure | insufficient_resources | scheduling_constraints | volume_mount_failure | permission_denied | dependency_unreachable | init_container_failure | ephemeral_storage_eviction | UNKNOWN | INVALID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| image_not_found | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| image_pull_auth | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| oom_killed | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| app_crash_startup | 0 | 0 | 0 | 9 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| missing_config_ref | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| bad_command | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| liveness_probe_failure | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| readiness_probe_failure | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| insufficient_resources | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| scheduling_constraints | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| volume_mount_failure | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| permission_denied | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 1 |
| dependency_unreachable | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 |
| init_container_failure | 0 | 0 | 0 | 0 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 |
| ephemeral_storage_eviction | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 |
