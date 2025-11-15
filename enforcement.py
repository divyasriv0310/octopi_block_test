# enforce.py
import json
import sys
from datetime import datetime
from typing import Literal

Decision = Literal["BLOCK", "ALLOW"]

def decide(score: int, threshold: int) -> Decision:
    """
    Decide whether to BLOCK or ALLOW based on the risk score.
    """
    return "BLOCK" if score >= threshold else "ALLOW"


def write_decision(repo_url: str, score: int, threshold: int, decision: Decision, path: str = "decision.json"):
    """
    Save the enforcement decision as a JSON file (machine-readable).
    """
    payload = {
        "timestamp": datetime.utcnow().isoformat(),
        "repo": repo_url,
        "score": score,
        "threshold": threshold,
        "decision": decision,
    }
    with open(path, "w") as f:
        json.dump(payload, f, indent=2)


def exit_with_decision(decision: Decision):
    """
    Print enforcement message and exit with appropriate code.
    """
    print(f"ENFORCEMENT:{decision}")
    # Exit code 2 = BLOCK, Exit code 0 = ALLOW
    sys.exit(2 if decision == "BLOCK" else 0)
