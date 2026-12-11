"""Tools for reading commit history."""

from ..core import git, log
from ..protocol import tool

REPO = "Path to the git repository"
LIMIT = "Maximum commits to return, up to 200"


@tool("Summarize a repository: branch, commits, files and activity dates.", repo=REPO)
def repo_summary(repo: str):
    newest = log(repo, 1)[0]
    return {
        "branch": git(repo, "rev-parse", "--abbrev-ref", "HEAD").strip(),
        "commits": int(git(repo, "rev-list", "--count", "HEAD")),
        "files": len(git(repo, "ls-files").splitlines()),
        "last_commit": newest,
    }


@tool("List recent commits, optionally by one author.",
      repo=REPO, author="Only commits whose author matches", limit=LIMIT)
def recent_commits(repo: str, author: str = "", limit: int = 20):
    return log(repo, limit, *([f"--author={author}"] if author else []))


@tool("Find commits whose message contains a text, ignoring case.",
      repo=REPO, text="Text to look for", limit=LIMIT)
def search_commits(repo: str, text: str, limit: int = 20):
    return log(repo, limit, "-i", "--fixed-strings", f"--grep={text}")


@tool("List the commits that changed a file, following renames.",
      repo=REPO, file="File path inside the repository", limit=LIMIT)
def file_history(repo: str, file: str, limit: int = 20):
    return log(repo, limit, "--follow", "--", file)
