from log_utils import log_run

findings = [
    ("aws_key", "src/app.py", "aws_access_key_id"),
    ("env_file", ".env", "filename_hint:.env"),
]

log_run(
    repo_url="https://github.com/octocat/Hello-World",
    score=120,
    decision="BLOCK",
    findings=findings
)

print("Telemetry entry written to telemetry.jsonl")
