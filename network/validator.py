"""Validate a proposed AV VLAN/IP inventory without contacting any hosts."""
from __future__ import annotations

import argparse
import csv
import ipaddress
import json
from pathlib import Path
import sys

REQUIRED_COLUMNS = {"device", "role", "vlan", "vlan_name", "ip_address", "address_method", "poe", "criticality"}


class NetworkPlanError(ValueError):
    pass


def validate_inventory(csv_path: Path, policy: dict) -> dict:
    vlans = policy.get("vlans")
    if not isinstance(vlans, dict) or not vlans:
        raise NetworkPlanError("Policy requires nonempty vlans object")
    networks = {}
    for vlan, settings in vlans.items():
        if not isinstance(settings, dict) or not isinstance(settings.get("subnet"), str) or not isinstance(settings.get("name"), str):
            raise NetworkPlanError(f"Invalid policy for VLAN {vlan}")
        try:
            networks[str(vlan)] = (ipaddress.ip_network(settings["subnet"], strict=True), settings["name"])
        except ValueError as exc:
            raise NetworkPlanError(f"Invalid subnet for VLAN {vlan}: {exc}") from exc
    with csv_path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or REQUIRED_COLUMNS - set(reader.fieldnames):
            raise NetworkPlanError("CSV missing required columns: " + ", ".join(sorted(REQUIRED_COLUMNS - set(reader.fieldnames or []))))
        rows = list(reader)
    if not rows:
        raise NetworkPlanError("Inventory must not be empty")
    issues = []
    seen_names, seen_ips = set(), set()
    for index, row in enumerate(rows, 2):
        name = (row.get("device") or "").strip()
        vlan = (row.get("vlan") or "").strip()
        ip_text = (row.get("ip_address") or "").strip()
        def error(code, detail):
            issues.append({"row": index, "device": name or "[unnamed]", "code": code, "detail": detail})
        if not name:
            error("MISSING_DEVICE", "Device name is empty")
        elif name.casefold() in seen_names:
            error("DUPLICATE_DEVICE", "Device name repeated")
        seen_names.add(name.casefold())
        if not ip_text:
            error("MISSING_IP", "IP address is empty")
        elif ip_text in seen_ips:
            error("DUPLICATE_IP", "IP address repeated")
        seen_ips.add(ip_text)
        if vlan not in networks:
            error("UNKNOWN_VLAN", f"VLAN {vlan!r} not in policy")
        if vlan in networks and row.get("vlan_name", "").strip() != networks[vlan][1]:
            error("VLAN_NAME_MISMATCH", "Inventory VLAN name disagrees with policy")
        try:
            ip = ipaddress.ip_address(ip_text)
            if not isinstance(ip, ipaddress.IPv4Address):
                error("NOT_IPV4", "Expected IPv4 address")
            elif vlan in networks and (ip not in networks[vlan][0] or ip in {networks[vlan][0].network_address, networks[vlan][0].broadcast_address}):
                error("IP_OUTSIDE_SUBNET", "IP not a usable host in its VLAN subnet")
        except ValueError:
            if ip_text:
                error("INVALID_IP", "Malformed IP address")
        if (row.get("poe") or "").lower() not in {"yes", "no"}:
            error("INVALID_POE", "PoE must be yes or no")
        if (row.get("criticality") or "").lower() not in {"low", "medium", "high", "critical"}:
            error("INVALID_CRITICALITY", "Unrecognized criticality")
        if (row.get("address_method") or "").lower() not in {"static", "dhcp", "reservation"}:
            error("INVALID_ADDRESS_METHOD", "Unrecognized address method")
    return {"schema_version": 1, "mode": "offline-design-validation", "status": "FAIL" if issues else "PASS", "devices_checked": len(rows), "issue_count": len(issues), "issues": issues,
            "disclaimer": "Validates a planning CSV only; does not confirm live switch/device configuration."}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=Path("configs/network-plan.csv"))
    parser.add_argument("--policy", type=Path, default=Path("configs/network-policy.example.json"))
    parser.add_argument("--out", type=Path, default=Path("reports/network-plan-validation.json"))
    args = parser.parse_args(argv)
    try:
        report = validate_inventory(args.csv, json.loads(args.policy.read_text(encoding="utf-8")))
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    except (OSError, json.JSONDecodeError, NetworkPlanError) as exc:
        print(f"Validation error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
