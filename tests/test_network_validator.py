import csv
from pathlib import Path
import tempfile
import unittest

from network.validator import validate_inventory

ROOT = Path(__file__).resolve().parents[1]
POLICY = {"vlans": {"10": {"name": "CONTROL", "subnet": "192.0.2.0/24"}}}
HEADERS = ["device", "role", "vlan", "vlan_name", "ip_address", "address_method", "poe", "criticality"]


class NetworkValidatorTests(unittest.TestCase):
    def make_csv(self, rows):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        path = Path(temporary.name) / "inventory.csv"
        with path.open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=HEADERS)
            writer.writeheader()
            writer.writerows(rows)
        return path

    def good_row(self, **overrides):
        row = dict(device="Switch 01", role="AV", vlan="10", vlan_name="CONTROL", ip_address="192.0.2.10", address_method="static", poe="no", criticality="high")
        row.update(overrides)
        return row

    def test_good_inventory(self):
        result = validate_inventory(self.make_csv([self.good_row()]), POLICY)
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["devices_checked"], 1)

    def test_duplicate_ip_and_device(self):
        rows = [self.good_row(), self.good_row()]
        issues = validate_inventory(self.make_csv(rows), POLICY)["issues"]
        self.assertIn("DUPLICATE_IP", {i["code"] for i in issues})
        self.assertIn("DUPLICATE_DEVICE", {i["code"] for i in issues})

    def test_wrong_subnet_and_name(self):
        row = self.good_row(ip_address="198.51.100.3", vlan_name="VIDEO")
        codes = {i["code"] for i in validate_inventory(self.make_csv([row]), POLICY)["issues"]}
        self.assertIn("IP_OUTSIDE_SUBNET", codes)
        self.assertIn("VLAN_NAME_MISMATCH", codes)

    def test_reject_invalid_ip_and_invalid_poe(self):
        row = self.good_row(ip_address="notanip", poe="maybe")
        codes = {i["code"] for i in validate_inventory(self.make_csv([row]), POLICY)["issues"]}
        self.assertEqual(codes, {"INVALID_IP", "INVALID_POE"})

    def test_network_address_not_usable(self):
        row = self.good_row(ip_address="192.0.2.0")
        codes = {i["code"] for i in validate_inventory(self.make_csv([row]), POLICY)["issues"]}
        self.assertIn("IP_OUTSIDE_SUBNET", codes)


if __name__ == "__main__":
    unittest.main()
