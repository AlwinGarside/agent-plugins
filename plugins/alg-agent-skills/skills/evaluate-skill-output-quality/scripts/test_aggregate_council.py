"""Exercise paired scoring on a small synthetic iteration."""
import json
import tempfile
import unittest
from pathlib import Path

from aggregate_council import aggregate


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(content), encoding="utf-8")


class CouncilTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.runner = self.root / "eval-demo" / "a"
        write(self.root / "council.json", {
            "models": ["a", "b"], "baseline": "old_skill",
            "cases": {"demo": 1}, "mechanical": {"demo": [1]},
        })
        write(self.root / "evals.json", {"evals": [{"id": 1, "assertions": ["file", "content"]}]})
        self.vote = {"passed": True, "evidence": "Both records are listed"}
        self.check = {"text": "content", "votes": {"a": self.vote}, **self.vote}
        self.grades = {"assertion_results": [
            {"text": "file", "passed": True, "evidence": "File exists"}, self.check,
        ]}
        write(self.runner / "with_skill/outputs/answer.json", [1, 2])
        write(self.runner / "with_skill/grading.json", self.grades)
        self.old = self.runner / "old_skill"

    def test_missing_answer_and_missing_grade_have_different_coverage(self):
        for status, expected in (("missing_output", 1), ("missing_grade", 2)):
            with self.subTest(status=status):
                report = aggregate(self.root)
                self.assertEqual(report["planned_answers"], 4)
                self.assertEqual(report["grade_coverage"]["a"]["expected"], expected)
                self.assertEqual(report["grade_coverage"]["a"]["valid"], 1)
                missing = report["models"]["a"]["missing_pairs"]["demo"]
                self.assertEqual(missing["old_skill"]["status"], status)
                self.assertEqual(report["completed_pairs"], 0)
                self.assertIsNone(report["models"]["a"]["run_summary"]["delta"]["pass_rate"])
            write(self.old / "outputs/answer.json", [1])

    def test_only_matched_metrics_and_one_result_per_assertion(self):
        write(self.old / "outputs/answer.json", [1])
        self.check["passed"] = False
        self.check["votes"] = {"b": {"passed": False, "evidence": "Second record missing"}}
        write(self.old / "grading.json", self.grades)
        write(self.old / "timing.json", {"duration_ms": None, "total_tokens": 0})
        write(self.runner / "with_skill/timing.json", {"duration_ms": 500, "total_tokens": 24})
        report = aggregate(self.root)
        self.assertEqual(report["total_votes"], 2)
        self.assertEqual(report["totals"]["with_skill"]["passed"], 2)
        delta = report["models"]["a"]["run_summary"]["delta"]
        self.assertEqual(delta, {"pass_rate": 0.5, "tokens": 24, "time_seconds": None})

    def test_tied_grade_is_visible_and_excludes_pair(self):
        write(self.old / "outputs/answer.json", [1])
        self.check["votes"]["b"] = {"passed": False, "evidence": "Missing record"}
        write(self.old / "grading.json", self.grades)
        with self.assertRaisesRegex(ValueError, "null verdict"):
            aggregate(self.root)
        self.check["passed"] = None
        write(self.old / "grading.json", self.grades)
        report = aggregate(self.root)
        self.assertEqual(report["completed_pairs"], 0)
        self.assertEqual(report["disagreements"][0]["assertion"], 2)
        self.assertEqual(report["models"]["a"]["missing_pairs"]["demo"]["old_skill"]["assertions"], [2])

    def test_mechanical_checks_cannot_receive_votes(self):
        self.grades["assertion_results"][0]["votes"] = {"a": self.vote}
        write(self.runner / "with_skill/grading.json", self.grades)
        with self.assertRaisesRegex(ValueError, "Mechanical check"):
            aggregate(self.root)


if __name__ == "__main__":
    unittest.main()
