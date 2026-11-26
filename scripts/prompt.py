"""Single source of truth for the RCA prompt. Used by build_sft.py, eval/build_exam.py, run_baseline.py."""

LABELS_DESC = [
    ("image_not_found", "ErrImagePull/ImagePullBackOff because the image name or tag does not exist ('not found', 'manifest unknown')"),
    ("image_pull_auth", "ImagePullBackOff because registry access is denied ('unauthorized', 'pull access denied', missing imagePullSecret)"),
    ("oom_killed", "container killed for exceeding its memory limit (lastState OOMKilled, exit code 137)"),
    ("app_crash_startup", "CrashLoopBackOff from the application itself failing at startup (exception, bad/missing config file, invalid argument)"),
    ("missing_config_ref", "CreateContainerConfigError: referenced ConfigMap/Secret or key does not exist"),
    ("bad_command", "container cannot start because the command/entrypoint is wrong ('executable file not found', exit 127/126, StartError)"),
    ("liveness_probe_failure", "liveness probe fails so kubelet kills and restarts a container whose app logs look healthy"),
    ("readiness_probe_failure", "pod is Running but 0/1 Ready because the readiness probe fails; no restarts"),
    ("insufficient_resources", "Pending, FailedScheduling: Insufficient cpu/memory/ephemeral-storage on all nodes"),
    ("scheduling_constraints", "Pending, FailedScheduling: nodeSelector/affinity does not match any node, or untolerated taint"),
    ("volume_mount_failure", "Pending/ContainerCreating: PVC unbound or missing, FailedMount, missing volume source"),
    ("permission_denied", "runAsNonRoot violation, 'permission denied', or read-only filesystem write"),
    ("dependency_unreachable", "app crashes because a database/service/URL it needs is unreachable (connection refused, timeout, DNS failure)"),
    ("init_container_failure", "an init container fails (Init:Error / Init:CrashLoopBackOff), so the main container never starts"),
    ("ephemeral_storage_eviction", "pod evicted or killed for exceeding ephemeral storage / emptyDir size limit"),
]
LABELS = [l for l, _ in LABELS_DESC]

SYSTEM_PROMPT = (
    "You are a Kubernetes SRE. You are given a diagnostic bundle for one failing pod "
    "(### POD status, ### EVENTS, ### LOGS). Identify the root cause and choose exactly one category.\n\n"
    "Categories:\n"
    + "\n".join(f"- {l}: {d}" for l, d in LABELS_DESC)
    + "\n\nRespond with ONLY a JSON object, no prose and no code fences:\n"
    '{"category": "<one of the categories above>", "root_cause": "<1-2 sentences citing the evidence>", '
    '"fix": "<concrete fix: kubectl command or YAML change>"}'
)


def build_prompt(bundle_text: str) -> str:
    return f"{SYSTEM_PROMPT}\n\n=== DIAGNOSTIC BUNDLE ===\n{bundle_text.strip()}\n=== END BUNDLE ===\n\nJSON:"
