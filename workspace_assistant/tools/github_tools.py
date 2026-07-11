from typing import Optional
from dotenv import load_dotenv
import os
import requests

load_dotenv()

def list_repos(username: Optional[str] = None, per_page: int = 100) -> dict:
    """List GitHub repositories for the authenticated user or a public username.

    Args:
        username: optional GitHub username. If omitted, lists authenticated user's repos.
        per_page: number of repos to fetch (max 100).

    Returns:
        dict with 'status' and 'repos' or 'message'.
    """
    token = os.getenv("GITHUB_PERSONAL_ACCESS_TOKEN")
    if not token:
        return {"status": "error", "message": "GITHUB_PERSONAL_ACCESS_TOKEN not set"}

    headers = {"Authorization": f"token {token}"}
    try:
        if username:
            url = f"https://api.github.com/users/{username}/repos"
            resp = requests.get(url, headers=headers, params={"per_page": per_page}, timeout=15)
        else:
            resp = requests.get("https://api.github.com/user/repos", headers=headers, params={"per_page": per_page}, timeout=15)

        if resp.status_code != 200:
            # include GitHub error payload for diagnostics (safe for logs)
            try:
                detail = resp.json()
            except Exception:
                detail = {"status_code": resp.status_code}
            return {"status": "error", "message": "GitHub API error", "detail": detail}

        repos = resp.json()
        simplified = [
            {
                "full_name": r.get("full_name"),
                "description": r.get("description"),
                "private": r.get("private"),
            }
            for r in repos
        ]
        return {"status": "success", "repos": simplified}
    except Exception as e:
        return {"status": "error", "message": str(e)}


def get_repo(full_name: str) -> dict:
    """Get repository metadata for `owner/repo` (full_name)."""
    token = os.getenv("GITHUB_PERSONAL_ACCESS_TOKEN")
    if not token:
        return {"status": "error", "message": "GITHUB_PERSONAL_ACCESS_TOKEN not set"}
    headers = {"Authorization": f"token {token}"}
    try:
        url = f"https://api.github.com/repos/{full_name}"
        resp = requests.get(url, headers=headers, timeout=15)
        if resp.status_code != 200:
            try:
                detail = resp.json()
            except Exception:
                detail = {"status_code": resp.status_code}
            return {"status": "error", "message": "GitHub API error", "detail": detail}
        r = resp.json()
        simplified = {
            "full_name": r.get("full_name"),
            "description": r.get("description"),
            "private": r.get("private"),
            "language": r.get("language"),
            "stars": r.get("stargazers_count"),
            "forks": r.get("forks_count"),
            "open_issues": r.get("open_issues_count"),
            "license": r.get("license", {}).get("name") if r.get("license") else None,
            "default_branch": r.get("default_branch"),
            "html_url": r.get("html_url"),
        }
        return {"status": "success", "repo": simplified}
    except Exception as e:
        return {"status": "error", "message": str(e)}


def summarize_repo(full_name: str) -> dict:
    """Return a concise summary for a repository using metadata."""
    meta = get_repo(full_name)
    if meta.get("status") != "success":
        return meta
    r = meta.get("repo")
    summary = (
        f"Repository {r.get('full_name')}: {r.get('description') or 'No description.'} "
        f"Language: {r.get('language')}. Stars: {r.get('stars')}, Forks: {r.get('forks')}. "
        f"Open issues: {r.get('open_issues')}. Default branch: {r.get('default_branch')}. "
        f"URL: {r.get('html_url')}"
    )
    return {"status": "success", "summary": summary, "meta": r}


def list_issues(full_name: str, state: str = "open", per_page: int = 30) -> dict:
    """List issues for a repository (owner/repo)."""
    token = os.getenv("GITHUB_PERSONAL_ACCESS_TOKEN")
    if not token:
        return {"status": "error", "message": "GITHUB_PERSONAL_ACCESS_TOKEN not set"}
    headers = {"Authorization": f"token {token}"}
    try:
        url = f"https://api.github.com/repos/{full_name}/issues"
        resp = requests.get(url, headers=headers, params={"state": state, "per_page": per_page}, timeout=15)
        if resp.status_code != 200:
            try:
                detail = resp.json()
            except Exception:
                detail = {"status_code": resp.status_code}
            return {"status": "error", "message": "GitHub API error", "detail": detail}
        issues = resp.json()
        simplified = [{"number": i.get("number"), "title": i.get("title"), "state": i.get("state")} for i in issues]
        return {"status": "success", "issues": simplified}
    except Exception as e:
        return {"status": "error", "message": str(e)}


def create_issue(full_name: str, title: str, body: Optional[str] = None) -> dict:
    """Create an issue in the given repository (owner/repo)."""
    token = os.getenv("GITHUB_PERSONAL_ACCESS_TOKEN")
    if not token:
        return {"status": "error", "message": "GITHUB_PERSONAL_ACCESS_TOKEN not set"}
    headers = {"Authorization": f"token {token}", "Accept": "application/vnd.github+json"}
    try:
        url = f"https://api.github.com/repos/{full_name}/issues"
        payload = {"title": title}
        if body:
            payload["body"] = body
        resp = requests.post(url, headers=headers, json=payload, timeout=15)
        if resp.status_code not in (200, 201):
            try:
                detail = resp.json()
            except Exception:
                detail = {"status_code": resp.status_code}
            return {"status": "error", "message": "GitHub API error", "detail": detail}
        issue = resp.json()
        return {"status": "success", "issue": {"number": issue.get("number"), "title": issue.get("title"), "url": issue.get("html_url")}}
    except Exception as e:
        return {"status": "error", "message": str(e)}


# Aliases matching requested names for clarity
list_my_github_repos = list_repos
list_open_issues = list_issues
create_github_issue = create_issue

# Export raw functions for agent wrapping
github_tools = [list_repos, get_repo, summarize_repo, list_issues, create_issue]
