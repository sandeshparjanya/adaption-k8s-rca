# Exam report

- n = 150
- JSON validity: 96.7% (145/150)
- Category accuracy: 72.0% (108/150)
- Macro-F1 (15 classes with support): 0.667

## Per-class

| label | P | R | F1 | support |
|---|---|---|---|---|
| image_not_found | 0.91 | 1.00 | 0.95 | 10 |
| image_pull_auth | 0.56 | 1.00 | 0.71 | 10 |
| oom_killed | 1.00 | 1.00 | 1.00 | 10 |
| app_crash_startup | 1.00 | 0.80 | 0.89 | 10 |
| missing_config_ref | 0.48 | 1.00 | 0.65 | 10 |
| bad_command | 1.00 | 0.40 | 0.57 | 10 |
| liveness_probe_failure | 0.56 | 1.00 | 0.71 | 10 |
| readiness_probe_failure | 0.00 | 0.00 | 0.00 | 10 |
| insufficient_resources | 1.00 | 0.50 | 0.67 | 10 |
| scheduling_constraints | 1.00 | 1.00 | 1.00 | 10 |
| volume_mount_failure | 1.00 | 0.10 | 0.18 | 10 |
| permission_denied | 1.00 | 1.00 | 1.00 | 10 |
| dependency_unreachable | 0.77 | 1.00 | 0.87 | 10 |
| init_container_failure | 0.00 | 0.00 | 0.00 | 10 |
| ephemeral_storage_eviction | 0.67 | 1.00 | 0.80 | 10 |

## Confusion matrix (rows = gold, cols = predicted)

| gold \ pred | image_not_found | image_pull_auth | oom_killed | app_crash_startup | missing_config_ref | bad_command | liveness_probe_failure | readiness_probe_failure | insufficient_resources | scheduling_constraints | volume_mount_failure | permission_denied | dependency_unreachable | init_container_failure | ephemeral_storage_eviction | UNKNOWN | INVALID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| image_not_found | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| image_pull_auth | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| oom_killed | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| app_crash_startup | 0 | 2 | 0 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| missing_config_ref | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| bad_command | 0 | 5 | 0 | 0 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| liveness_probe_failure | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| readiness_probe_failure | 1 | 1 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| insufficient_resources | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 |
| scheduling_constraints | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| volume_mount_failure | 0 | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 2 |
| permission_denied | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 |
| dependency_unreachable | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 |
| init_container_failure | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 2 |
| ephemeral_storage_eviction | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 |
