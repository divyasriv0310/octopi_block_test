# log_utils.py
import json
from datetime import datetime
from typing import List, Tuple

Finding = Tuple[str, str, str]  # (type, file_path, detail)

def log_run(repo_url: str, score: int, decision: str, findings: List[Finding], path: str = "telemetry.jsonl"):
    """
    Append a structured telemetry log entry to a JSONL file.
    Each run = one line.
    """
    event = {
        "timestamp": datetime.utcnow().isoformat(),
        "repo": repo_url,
        "score": score,
        "decision": decision,
        "findings": [
            {"type": ftype, "file": fpath, "detail": detail}
            for (ftype, fpath, detail) in findings
        ],
    }

    with open(path, "a") as f:
        f.write(json.dumps(event) + "\n")
