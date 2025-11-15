# score.py
from typing import Dict, List, Tuple
Finding = Tuple[str, str, str]  # (type, file_path, detail)

def compute_score(findings: List[Finding], weights: Dict[str, int]) -> int:
    """
    Calculate a total risk score.
    Each finding type adds its configured weight.
    Unknown types default to 10 points.
    """
    score = 0
    for ftype, _, _ in findings:
        score += weights.get(ftype, 10)
    return score
