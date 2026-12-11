import unittest

from git_insight_mcp.tools import history
from helper import RepoTest


class HistoryTest(RepoTest):
    def test_summary(self):
        summary = history.repo_summary(self.repo)
        self.assertEqual((summary["branch"], summary["commits"], summary["files"]),
                         ("master", 2, 1))

    def test_recent_commits(self):
        commits = history.recent_commits(self.repo, limit=1)
        self.assertEqual([c["subject"] for c in commits], ["Fix the first file"])
        self.assertEqual(history.recent_commits(self.repo, author="Nobody"), [])

    def test_search(self):
        found = history.search_commits(self.repo, "FIX")
        self.assertEqual(len(found), 1)

    def test_file_history_follows_renames(self):
        self.git("mv", "a.txt", "b.txt")
        self.git("commit", "-q", "-m", "Rename")
        self.assertEqual(len(history.file_history(self.repo, "b.txt")), 3)

    def test_missing_folder(self):
        with self.assertRaises(ValueError):
            history.repo_summary(self.repo + "/none")


if __name__ == "__main__":
    unittest.main()
