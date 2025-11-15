# main.py
import argparse
import yaml
from ingestion import fetch_files
from detection import detect_findings
from scoring import compute_score
from enforcement import decide, write_decision, exit_with_decision
from log_utils import log_run


def load_config(path: str) -> dict:
    """
    Load configuration values from a YAML file.
    """
    with open(path, "r") as f:
        return yaml.safe_load(f)


def parse_args():
    """
    Parse CLI arguments (repo URL, threshold, etc.).
    """
    p = argparse.ArgumentParser(description="Octopi Agentic Security Pipeline")
    p.add_argument("--repo", dest="repo_url", help="Public GitHub repo URL")
    p.add_argument("--threshold", type=int, help="Risk threshold (0–100)")
    p.add_argument("--config", default="config.yaml", help="Path to YAML config file")
    p.add_argument("--max-files", type=int, default=200, help="Limit for number of files fetched")
    return p.parse_args()


def main():
    args = parse_args()
    config = load_config(args.config)

    repo_url = args.repo_url or config.get("repo_url")
    threshold = args.threshold if args.threshold is not None else config.get("risk_threshold", 70)
    weights = config.get("weights", {})

    if not repo_url:
        raise SystemExit("❌ Missing repo URL (use --repo or set it in config.yaml)")

    print(f"\n🔍 Scanning repository: {repo_url}")
    print(f"Threshold: {threshold}\n")

    # Step 1: Ingest
    files = fetch_files(repo_url, max_files=args.max_files)
    print(f"📦 Fetched {len(files)} files from repository")

    # Step 2: Detect
    findings = detect_findings(files)
    print(f"🧠 Findings detected: {len(findings)}")
    for ftype, path, detail in findings[:10]:
        print(f"   - {ftype} in {path} ({detail})")
    if len(findings) > 10:
        print(f"   ... and {len(findings) - 10} more\n")

    # Step 3: Score
    score = compute_score(findings, weights)
    print(f"📊 Total risk score: {score} (threshold={threshold})")

    # Step 4: Enforce
    decision = decide(score, threshold)
    print(f"⚖️  Enforcement decision: {decision}")

    # Step 5: Write logs
    write_decision(repo_url, score, threshold, decision)
    log_run(repo_url, score, decision, findings)

    # Step 6: Exit with proper code (2 for BLOCK, 0 for ALLOW)
    exit_with_decision(decision)


if __name__ == "__main__":
    main()
