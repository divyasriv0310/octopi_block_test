# ingest.py
import os
import requests
from typing import Dict, List, Tuple
from dotenv import load_dotenv

# Load environment variables from .env if present
load_dotenv()

class GitHubIngestError(Exception):
    pass

def parse_owner_repo(repo_url: str) -> Tuple[str, str]:
    parts = repo_url.rstrip("/").split("/")
    if len(parts) < 2:
        raise GitHubIngestError(f"Invalid repo URL: {repo_url}")
    return parts[-2], parts[-1]

def _github_get(url: str) -> requests.Response:
    """
    Wrapper around requests.get that injects authentication headers.
    """
    headers = {"Accept": "application/vnd.github.v3+json"}
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"token {token}"
    r = requests.get(url, headers=headers)
    r.raise_for_status()
    return r

def fetch_files(repo_url: str, max_files: int = 500) -> Dict[str, str]:
    owner, repo = parse_owner_repo(repo_url)
    files: Dict[str, str] = {}

    # ✅ Step 1: detect the default branch dynamically
    meta_url = f"https://api.github.com/repos/{owner}/{repo}"
    meta = _github_get(meta_url).json()
    default_branch = meta.get("default_branch", "main")

    # ✅ Step 2: use that branch for the tree call
    api_url = f"https://api.github.com/repos/{owner}/{repo}/git/trees/{default_branch}?recursive=1"
    r = _github_get(api_url)
    data = r.json()
    tree = data.get("tree", [])
    if not tree:
        raise GitHubIngestError(f"No files found in repo tree for branch '{default_branch}'")

    # Rest of your logic unchanged
    SKIP_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".exe", ".dll", ".zip", ".tar", ".pdf"}
    MAX_SIZE = 200_000

    for item in tree:
        if item["type"] != "blob":
            continue
        path = item["path"]
        if any(path.endswith(ext) for ext in SKIP_EXTS):
            continue
        if len(files) >= max_files:
            break

        raw_url = f"https://raw.githubusercontent.com/{owner}/{repo}/{default_branch}/{path}"
        try:
            resp = _github_get(raw_url)
            if len(resp.content) > MAX_SIZE:
                continue
            files[path] = resp.text
        except requests.RequestException:
            continue

    return files
