from scoring import compute_score

# pretend findings from detection
findings = [
    ("aws_key", "src/api.py", "aws_access_key_id"),
    ("private_key", "keys/id_rsa", "private_key_block"),
    ("env_file", ".env", "filename_hint:.env"),
]

# pretend weights (same keys as in config.yaml)
weights = {
    "aws_key": 50,
    "private_key": 70,
    "env_file": 30
}

score = compute_score(findings, weights)
print("Findings:", len(findings))
print("Total risk score:", score)
