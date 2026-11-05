"""Tests for the AV commissioning report engine."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from commissioning.engine import PlanError, compile_report, render_html, render_markdown

ROOT = Path(__file__).resolve().parents[1]


class CommissioningEngineTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((ROOT / "configs/commissioning-sample.json").read_text())

    def test_sample_failed_and_incomplete(self):
        report = compile_report(self.plan, timestamp="2026-01-01T00:00:00+00:00")
        self.assertEqual(report["status"], "FAIL")
        self.assertEqual(report["summary"], {"PASS": 2, "FAIL": 1, "NOT_RUN": 1})
        self.assertTrue(report["simulation"])

    def test_required_not_run_is_incomplete(self):
        self.plan["tests"][-1]["outcome"] = "PASS"
        self.assertEqual(compile_report(self.plan)["status"], "INCOMPLETE")

    def test_optional_not_run_can_pass(self):
        self.plan["tests"][2]["outcome"] = "PASS"
        self.plan["tests"][3]["outcome"] = "NOT_RUN"
        self.assertEqual(compile_report(self.plan)["status"], "PASS")

    def test_live_pass_requires_evidence(self):
        self.plan["simulation"] = False
        self.plan["tests"][0]["evidence"] = ""
        with self.assertRaises(PlanError):
            compile_report(self.plan)

    def test_duplicate_ids_rejected(self):
        self.plan["tests"][1]["id"] = self.plan["tests"][0]["id"]
        with self.assertRaises(PlanError):
            compile_report(self.plan)

    def test_unknown_device_rejected(self):
        self.plan["tests"][0]["device_id"] = "missing"
        with self.assertRaises(PlanError):
            compile_report(self.plan)

    def test_reports_escape_html_and_markdown(self):
        self.plan["tests"][0]["name"] = '<script>alert("x")</script>|example'
        report = compile_report(self.plan)
        html = render_html(report)
        self.assertNotIn('<script>alert("x")</script>', html)
        self.assertIn('&lt;script&gt;', html)
        md = render_markdown(report)
        self.assertIn('\\|example', md)

    def test_cli_generates_three_reports(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "result"
            cmd = [sys.executable, "-m", "commissioning.engine", "--plan", "configs/commissioning-sample.json", "--out", str(out)]
            result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(result.returncode, 1, result.stderr)
            self.assertEqual({"report.json", "report.md", "report.html"}, {p.name for p in out.iterdir()})
            self.assertIn("SIMULATION", (out / "report.html").read_text())


if __name__ == "__main__":
    unittest.main()
