import re
from typing import Dict, List, Tuple

Finding = Tuple[str, str, str]  # (type, file_path, detail)

AWS_KEY_ID = re.compile(r"\bAKIA[0-9A-Z]{16}\b")
PRIVATE_KEY_BLOCK = re.compile(r"-----BEGIN (?:RSA )?PRIVATE KEY-----")

RISKY_HINTS = [
    ".env",
    "id_rsa",
    ".pem",
    "config.yml",
    "config.yaml",
    ".github/workflows",  # CI configs live here
    "docker-compose.yml",
]

def detect_findings(files: Dict[str, str]) -> List[Finding]:
    findings: List[Finding] = []

    for path, content in files.items():
        # filename heuristics
        for hint in RISKY_HINTS:
            if hint in path:
                findings.append(("env_file", path, f"filename_hint:{hint}"))
                break

        # regex secret patterns
        if AWS_KEY_ID.search(content):
            findings.append(("aws_key", path, "aws_access_key_id"))
        if PRIVATE_KEY_BLOCK.search(content):
            findings.append(("private_key", path, "private_key_pem_block"))

    return findings
