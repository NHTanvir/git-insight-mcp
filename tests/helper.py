import subprocess
import tempfile
import unittest
from pathlib import Path


class RepoTest(unittest.TestCase):
    """Gives each test a repository with two commits on master."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = temp.name
        self.git("init", "-q", "-b", "master")
        self.commit("a.txt", "one\n", "Add first file")
        self.commit("a.txt", "two\n", "Fix the first file")

    def git(self, *args):
        subprocess.run(
            ["git", "-c", "user.name=Ann", "-c", "user.email=ann@example.com",
             "-c", "commit.gpgsign=false", *args],
            cwd=self.repo, check=True, capture_output=True)

    def commit(self, name, text, message):
        (Path(self.repo) / name).write_text(text)
        self.git("add", name)
        self.git("commit", "-q", "-m", message)
