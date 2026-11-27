# Exam report

- n = 150
- JSON validity: 25.3% (38/150)
- Category accuracy: 15.3% (23/150)
- Macro-F1 (15 classes with support): 0.187

## Per-class

| label | P | R | F1 | support |
|---|---|---|---|---|
| image_not_found | 0.00 | 0.00 | 0.00 | 10 |
| image_pull_auth | 0.00 | 0.00 | 0.00 | 10 |
| oom_killed | 0.00 | 0.00 | 0.00 | 10 |
| app_crash_startup | 0.00 | 0.00 | 0.00 | 10 |
| missing_config_ref | 0.70 | 0.70 | 0.70 | 10 |
| bad_command | 0.00 | 0.00 | 0.00 | 10 |
| liveness_probe_failure | 1.00 | 0.30 | 0.46 | 10 |
| readiness_probe_failure | 0.00 | 0.00 | 0.00 | 10 |
| insufficient_resources | 1.00 | 0.50 | 0.67 | 10 |
| scheduling_constraints | 0.56 | 0.50 | 0.53 | 10 |
| volume_mount_failure | 0.00 | 0.00 | 0.00 | 10 |
| permission_denied | 0.00 | 0.00 | 0.00 | 10 |
| dependency_unreachable | 0.00 | 0.00 | 0.00 | 10 |
| init_container_failure | 0.14 | 0.10 | 0.12 | 10 |
| ephemeral_storage_eviction | 1.00 | 0.20 | 0.33 | 10 |

## Confusion matrix (rows = gold, cols = predicted)

| gold \ pred | image_not_found | image_pull_auth | oom_killed | app_crash_startup | missing_config_ref | bad_command | liveness_probe_failure | readiness_probe_failure | insufficient_resources | scheduling_constraints | volume_mount_failure | permission_denied | dependency_unreachable | init_container_failure | ephemeral_storage_eviction | UNKNOWN | INVALID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| image_not_found | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 |
| image_pull_auth | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 |
| oom_killed | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 0 | 0 | 6 |
| app_crash_startup | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 |
| missing_config_ref | 0 | 0 | 0 | 0 | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| bad_command | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 |
| liveness_probe_failure | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7 |
| readiness_probe_failure | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 |
| insufficient_resources | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| scheduling_constraints | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| volume_mount_failure | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| permission_denied | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 |
| dependency_unreachable | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 8 |
| init_container_failure | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 9 |
| ephemeral_storage_eviction | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 8 |
