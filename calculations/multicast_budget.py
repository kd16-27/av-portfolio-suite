"""Offline bandwidth planning for a single inter-switch multicast trunk.

One source port per group, all sources on switch A, receiver ports on B.
No unknown-group flooding, routed multicast, background traffic or other paths.
Rates are one-way offered loads before drops, not measured hardware throughput.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
import sys
from typing import Any


def number(value: Any, name: str, *, positive: bool = False) -> Decimal:
    """Require a finite JSON number in a bounded, nonnegative range."""
    if type(value) not in (int, float, Decimal):
        raise ValueError(f"{name}: expected a number")
    try:
        result = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError(f"{name}: invalid number") from exc
    if not result.is_finite() or result < 0 or result > 1_000_000_000:
        raise ValueError(f"{name}: must be finite and between 0 and 1e9")
    if positive and result < Decimal("0.000001"):
        raise ValueError(f"{name}: must be at least 0.000001")
    return result


def name(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip()) and len(value) <= 128


def budget(plan: dict) -> dict:
    """Validate a plan and calculate source, trunk and per-receiver offered loads."""
    if not isinstance(plan, dict):
        raise ValueError("Plan must be an object")
    sources = plan.get("sources")
    receivers = plan.get("receivers")
    if not isinstance(sources, dict) or not 1 <= len(sources) <= 4096:
        raise ValueError("sources must be an object with 1–4096 source groups")
    if not isinstance(receivers, dict) or len(receivers) > 4096:
        raise ValueError("receivers must be an object with at most 4096 ports")
    trunk_capacity = number(plan.get("trunk_capacity_mbps"), "trunk capacity", positive=True)
    overhead = number(plan.get("overhead_percent", 0), "overhead percent")
    if overhead > 100:
        raise ValueError("overhead percent must be between 0 and 100")
    factor = 1 + overhead / 100

    rates = {}
    capacities = {}
    for group, source in sources.items():
        if not name(group) or not isinstance(source, dict):
            raise ValueError("Each source needs a group ID and an object")
        rates[group] = number(source.get("rate_mbps"), f"source {group} rate", positive=True)
        capacities[group] = number(source.get("capacity_mbps"), f"source {group} capacity", positive=True)

    def link(payload: Decimal, capacity: Decimal) -> dict:
        offered = payload * factor
        status = "oversubscribed" if offered > capacity else (
            "at_capacity" if offered == capacity else "within_capacity")
        return {
            "payload_mbps": float(payload),
            "budget_mbps": float(offered),
            "capacity_mbps": float(capacity),
            "headroom_mbps": float(capacity - offered),
            "utilization_percent": float(offered / capacity * 100),
            "status": status,
        }

    requested = set()
    receiver_ports = {}
    payload_egress = Decimal(0)
    for port, receiver in receivers.items():
        if not name(port) or not isinstance(receiver, dict):
            raise ValueError("Each receiver needs a port ID and an object")
        groups = receiver.get("groups")
        if not isinstance(groups, list) or len(groups) > len(rates):
            raise ValueError(f"receiver {port}: invalid group list")
        if any(not name(group) or group not in rates for group in groups):
            raise ValueError(f"receiver {port}: unknown group")
        if len(set(groups)) != len(groups):
            raise ValueError(f"receiver {port}: duplicate subscription")
        capacity = number(receiver.get("capacity_mbps"), f"receiver {port} capacity", positive=True)
        payload = sum((rates[group] for group in groups), Decimal(0))
        requested.update(groups)
        payload_egress += payload
        receiver_ports[port] = link(payload, capacity)

    source_ports = {group: link(rate, capacities[group]) for group, rate in rates.items()}
    trunk = link(sum((rates[group] for group in requested), Decimal(0)), trunk_capacity)
    overloaded = [f"source:{group}" for group, port in source_ports.items()
                  if port["status"] == "oversubscribed"]
    overloaded += [f"receiver:{name}" for name, port in receiver_ports.items()
                   if port["status"] == "oversubscribed"]
    if trunk["status"] == "oversubscribed":
        overloaded.append("trunk")
    at_capacity = [f"source:{group}" for group, port in source_ports.items()
                   if port["status"] == "at_capacity"]
    at_capacity += [f"receiver:{name}" for name, port in receiver_ports.items()
                    if port["status"] == "at_capacity"]
    if trunk["status"] == "at_capacity":
        at_capacity.append("trunk")
    return {
        "schema_version": 1,
        "basis": "single trunk; known subscriptions; offered load before drops; no hardware measurements",
        "overhead_percent": float(overhead),
        "distinct_groups_crossing_trunk": sorted(requested),
        "source_payload_mbps": float(sum(rates.values())),
        "source_budget_mbps": float(sum(rates.values()) * factor),
        "trunk": trunk,
        "receiver_aggregate_payload_mbps": float(payload_egress),
        "receiver_aggregate_budget_mbps": float(payload_egress * factor),
        "busiest_receiver_budget_mbps": max(
            (port["budget_mbps"] for port in receiver_ports.values()), default=0.0),
        "source_ports": source_ports,
        "receiver_ports": receiver_ports,
        "oversubscribed_links": overloaded,
        "links_at_capacity": at_capacity,
    }


def demo() -> dict:
    """Fictional 12-source, 24-receiver example; only six groups requested."""
    return {
        "sources": {f"g{i}": {"rate_mbps": 600, "capacity_mbps": 1000}
                    for i in range(1, 13)},
        "receivers": {f"decoder-{i+1:02}": {"groups": [f"g{i % 6 + 1}"],
                                             "capacity_mbps": 1000}
                      for i in range(24)},
        "trunk_capacity_mbps": 10000,
        "overhead_percent": 0,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", nargs="?", type=Path,
                        help="Local JSON plan (omit for fictional demo)")
    args = parser.parse_args()
    try:
        if args.plan:
            if args.plan.stat().st_size > 2_000_000:
                raise ValueError("JSON plan exceeds 2 MB")
            plan = json.loads(args.plan.read_text(encoding="utf-8"),
                              parse_float=Decimal)
        else:
            plan = demo()
        result = budget(plan)
    except (ValueError, OSError, ArithmeticError) as exc:
        print(f"Invalid plan: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, allow_nan=False))
    # Valid plans still return success when a modeled link is saturated.
    # Automation should use the explicit status and link fields.
    return 0


if __name__ == "__main__":
    sys.exit(main())
