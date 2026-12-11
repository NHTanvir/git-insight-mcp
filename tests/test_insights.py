import unittest

from git_insight_mcp.tools import insights
from helper import RepoTest


class InsightsTest(RepoTest):
    def test_hotspots(self):
        self.assertEqual(insights.change_hotspots(self.repo),
                         [{"file": "a.txt", "changes": 2}])

    def test_contributors(self):
        self.assertEqual(insights.contributors(self.repo),
                         [{"author": "Ann", "commits": 2}])

    def test_compare_branches(self):
        self.git("checkout", "-q", "-b", "work")
        self.commit("b.txt", "new\n", "Add second file")
        result = insights.compare_branches(self.repo, "master", "work")
        self.assertEqual((result["ahead"], result["behind"]), (1, 0))
        self.assertEqual(result["files"][0]["file"], "b.txt")

    def test_option_is_not_a_revision(self):
        with self.assertRaises(ValueError):
            insights.compare_branches(self.repo, "--output=x", "master")

    def test_stale_branches(self):
        self.assertEqual(insights.stale_branches(self.repo), [])
        self.assertEqual(len(insights.stale_branches(self.repo, days=-1)), 1)


if __name__ == "__main__":
    unittest.main()
