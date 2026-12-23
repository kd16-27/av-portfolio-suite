import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from calculations.multicast_budget import budget, demo


class MulticastBudgetTests(unittest.TestCase):
    def test_uniform_replication(self):
        result = budget(demo())
        self.assertEqual(result["source_payload_mbps"], 7200)
        self.assertEqual(result["trunk"]["payload_mbps"], 3600)
        self.assertEqual(result["receiver_aggregate_payload_mbps"], 14400)
        self.assertEqual(result["busiest_receiver_budget_mbps"], 600)
        self.assertEqual(result["oversubscribed_links"], [])
        self.assertEqual(len(result["distinct_groups_crossing_trunk"]), 6)

    def test_mixed_rates_and_multi_subscription(self):
        plan = {
            "sources": {
                "a": {"rate_mbps": 600, "capacity_mbps": 1000},
                "b": {"rate_mbps": 400, "capacity_mbps": 1000},
                "c": {"rate_mbps": 250, "capacity_mbps": 1000},
                "d": {"rate_mbps": 150, "capacity_mbps": 1000},
            },
            "receivers": {
                "p1": {"groups": ["a", "b"], "capacity_mbps": 1000},
                "p2": {"groups": ["a"], "capacity_mbps": 1000},
                "p3": {"groups": ["c"], "capacity_mbps": 1000},
            },
            "trunk_capacity_mbps": 1200,
        }
        result = budget(plan)
        self.assertEqual(result["source_payload_mbps"], 1400)
        self.assertEqual(result["trunk"]["payload_mbps"], 1250)
        self.assertEqual(result["receiver_aggregate_payload_mbps"], 1850)
        self.assertEqual(result["receiver_ports"]["p1"]["status"], "at_capacity")
        self.assertEqual(result["oversubscribed_links"], ["trunk"])
        self.assertEqual(result["links_at_capacity"], ["receiver:p1"])

    def test_budget_overhead_and_link_congestion(self):
        plan = demo()
        plan["overhead_percent"] = 25
        plan["sources"]["g1"]["capacity_mbps"] = 700
        plan["receivers"]["decoder-01"]["capacity_mbps"] = 700
        result = budget(plan)
        self.assertEqual(result["trunk"]["budget_mbps"], 4500)
        self.assertEqual(result["receiver_ports"]["decoder-01"]["headroom_mbps"], -50)
        self.assertEqual(result["oversubscribed_links"], ["source:g1", "receiver:decoder-01"])

    def test_no_listeners(self):
        plan = demo()
        plan["receivers"] = {}
        result = budget(plan)
        self.assertEqual(result["source_payload_mbps"], 7200)
        self.assertEqual(result["trunk"]["payload_mbps"], 0)
        self.assertEqual(result["receiver_aggregate_payload_mbps"], 0)
        self.assertEqual(result["busiest_receiver_budget_mbps"], 0)

    def test_idle_receiver(self):
        plan = demo()
        plan["receivers"]["idle"] = {"groups": [], "capacity_mbps": 1000}
        self.assertEqual(budget(plan)["receiver_ports"]["idle"]["budget_mbps"], 0)

    def test_unknown_group_rejected(self):
        plan = demo()
        plan["receivers"]["decoder-01"]["groups"] = ["missing"]
        with self.assertRaises(ValueError):
            budget(plan)

    def test_duplicate_subscription_rejected(self):
        plan = demo()
        plan["receivers"]["decoder-01"]["groups"] = ["g1", "g1"]
        with self.assertRaises(ValueError):
            budget(plan)

    def test_invalid_numeric_inputs(self):
        for value in (0, -1, float("inf"), float("nan"), True, "100"):
            with self.subTest(value=value):
                plan = demo()
                plan["sources"]["g1"]["rate_mbps"] = value
                with self.assertRaises(ValueError):
                    budget(plan)
        plan = demo()
        plan["trunk_capacity_mbps"] = 0
        with self.assertRaises(ValueError):
            budget(plan)

    def test_fractional_capacity_boundary(self):
        plan = {
            "sources": {
                "a": {"rate_mbps": 0.1, "capacity_mbps": 1},
                "b": {"rate_mbps": 0.2, "capacity_mbps": 1},
            },
            "receivers": {"p1": {"groups": ["a", "b"], "capacity_mbps": 0.3}},
            "trunk_capacity_mbps": 0.3,
        }
        result = budget(plan)
        self.assertEqual(result["links_at_capacity"], ["receiver:p1", "trunk"])
        self.assertEqual(result["oversubscribed_links"], [])

    def test_invalid_json_cli(self):
        script = Path(__file__).resolve().parents[1] / "calculations/multicast_budget.py"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.json"
            path.write_text('{"sources": []}', encoding="utf-8")
            run = subprocess.run([sys.executable, str(script), str(path)],
                                 text=True, capture_output=True)
            self.assertEqual(run.returncode, 2)
            self.assertIn("Invalid plan:", run.stderr)
            self.assertEqual(run.stdout, "")

    def test_json_cli(self):
        script = Path(__file__).resolve().parents[1] / "calculations/multicast_budget.py"
        run = subprocess.run([sys.executable, str(script)], text=True,
                             capture_output=True, check=True)
        self.assertEqual(json.loads(run.stdout)["trunk"]["budget_mbps"], 3600)


if __name__ == "__main__":
    unittest.main()
