"""Run read-only git commands."""

import os
import subprocess
from pathlib import Path

SAFE_CONFIG = ("-c", "core.fsmonitor=false", "-c", "core.quotepath=false",
               "-c", "log.showSignature=false")
LOG_FORMAT = "--format=%H%x1f%an%x1f%aI%x1f%s"


def git(repo, *args):
    folder = Path(repo).expanduser()
    if not folder.is_dir():
        raise ValueError(f"Not a directory: {repo}")
    result = subprocess.run(
        ["git", "--no-pager", *SAFE_CONFIG, *args], cwd=folder,
        stdin=subprocess.DEVNULL, capture_output=True, timeout=30,
        encoding="utf-8", errors="replace",
        env={**os.environ, "GIT_OPTIONAL_LOCKS": "0"})
    if result.returncode:
        raise ValueError(result.stderr.strip() or "git failed")
    return result.stdout


def log(repo, limit, *args):
    """Return commits as dictionaries, newest first."""
    count = max(1, min(limit, 200))
    output = git(repo, "log", f"-n{count}", LOG_FORMAT, *args)
    keys = ("hash", "author", "date", "subject")
    return [dict(zip(keys, line.split("\x1f", 3)))
            for line in output.split("\n") if line]


def revision(name):
    """Reject names that git would read as an option."""
    if not name or name.startswith("-"):
        raise ValueError(f"Invalid revision: {name!r}")
    return name
