"""Tools that summarize how a repository changes."""

import time
from collections import Counter

from ..core import git, revision
from ..protocol import tool

REPO = "Path to the git repository"


@tool("Rank the files changed most often in the last 1000 commits.",
      repo=REPO, limit="Maximum files to return")
def change_hotspots(repo: str, limit: int = 20):
    names = git(repo, "log", "-n1000", "--format=", "--name-only").splitlines()
    counts = Counter(name for name in names if name)
    return [{"file": name, "changes": count}
            for name, count in counts.most_common(max(1, limit))]


@tool("List contributors with their commit counts.", repo=REPO)
def contributors(repo: str):
    rows = (line.strip().split("\t", 1)
            for line in git(repo, "shortlog", "-sn", "HEAD").splitlines())
    return [{"author": name, "commits": int(count)} for count, name in rows]


@tool("Compare two branches: commits on each side and changed files.",
      repo=REPO, base="Branch to compare against", head="Branch with the changes")
def compare_branches(repo: str, base: str, head: str):
    span = f"{revision(base)}...{revision(head)}"
    behind, ahead = git(repo, "rev-list", "--left-right", "--count", span, "--").split()
    files = []
    stat = git(repo, "diff", "--numstat", "--no-ext-diff", "--no-textconv", span, "--")
    for line in stat.splitlines():
        added, removed, name = line.split("\t", 2)
        files.append({"file": name, "added": added, "removed": removed})
    return {"ahead": int(ahead), "behind": int(behind), "files": files}


@tool("List local branches with no commit for a number of days.",
      repo=REPO, days="Days without a commit")
def stale_branches(repo: str, days: int = 90):
    cutoff = time.time() - days * 86400
    fields = "--format=%(refname:short)%09%(committerdate:unix)%09%(authorname)"
    stale = []
    for line in git(repo, "for-each-ref", fields, "refs/heads").splitlines():
        name, date, author = line.split("\t", 2)
        if int(date) < cutoff:
            idle = int((time.time() - int(date)) // 86400)
            stale.append({"branch": name, "author": author, "idle_days": idle})
    return stale
