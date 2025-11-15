from ingestion import fetch_files
from detection import detect_findings

repo = "https://github.com/octocat/Hello-World"
files = fetch_files(repo)
findings = detect_findings(files)

print(f"Repo: {repo}")
print(f"Files fetched: {len(files)}")
print(f"Findings: {len(findings)}")
if findings:
    for f in findings:
        print(" -", f)
else:
    print("No risky files or secrets detected.")
