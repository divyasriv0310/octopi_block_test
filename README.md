A lightweight Python-based security scanner that analyzes public GitHub repositories for potential secrets and sensitive files.
It detects AWS keys, environment files, private key blocks, and risky configuration files using regex patterns, filename heuristics, and a simple scoring model.


Features:
1. Secret Detection
The scanner currently supports:
AWS Access Key ID detection
Private key blocks 

Sensitive filenames:
.env
.pem
id_rsa
common CI/CD configs
Basic heuristics based on file paths and extensions

2. Repository Ingestion
Recursively fetches files from public GitHub repositories
Skips large/binary files when needed
Handles subdirectories and rate limits (token recommended)

3. Scoring
Each finding adds a configured number of “risk points.”
Example default weights:
aws_key: 30
  private_key: 70
  env_file: 30
  ci_config: 20

4. Enforcement

If total score ≥ threshold (default 70), the scanner returns:

ENFORCEMENT: BLOCK

Otherwise:

ENFORCEMENT: ALLOW

5. Telemetry

Every run logs:
repo URL
total findings
scoring breakdown
final enforcement result
Output is written to: telemetry.jsonl

--> Project Structure
main.py
ingestion.py
detection.py
scoring.py
enforcement.py
log_utils.py
config.yaml
README.md
venv/


--> Setup
1. Clone the repository
git clone <your-repo-url>
cd octopi_task

2. Create a virtual environment

Windows

python -m venv venv
venv\Scripts\activate

Mac/Linux

python -m venv venv
source venv/bin/activate

3. Install dependencies
pip install requests pyyaml

Usage
Basic scan
python main.py --repo https://github.com/octocat/Hello-World

Limit files scanned
python main.py --repo https://github.com/some/repo --max-files 150

Example Output
Scanning repository: https://github.com/trufflesecurity/test_keys
Threshold: 70

Fetched 12 files
Findings detected: 1
aws_key in new_key.txt (aws_access_key_id)

Total risk score: 50
Enforcement decision: ALLOW
ENFORCEMENT:ALLOW