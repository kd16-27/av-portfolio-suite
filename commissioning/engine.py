"""Offline, stdlib-only commissioning report generator for a *fictional or authorized* AV lab.

No network operations or device probing occur. All results are supplied by the operator.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
from html import escape
import json
from pathlib import Path
import sys

VALID_OUTCOMES = {"PASS", "FAIL", "NOT_RUN"}


class PlanError(ValueError):
    """A commissioning plan is missing or contains invalid fields."""


def validate_plan(data: object) -> dict:
    if not isinstance(data, dict):
        raise PlanError("Plan must be a JSON object")
    if not isinstance(data.get("simulation"), bool):
        raise PlanError("'simulation' must be explicitly true or false")
    if not isinstance(data.get("site"), str) or not data["site"].strip():
        raise PlanError("'site' must be a nonempty string")
    devices = data.get("devices")
    tests = data.get("tests")
    if not isinstance(devices, list) or not devices:
        raise PlanError("'devices' must be a nonempty array")
    if not isinstance(tests, list) or not tests:
        raise PlanError("'tests' must be a nonempty array")

    device_ids: set[str] = set()
    for n, device in enumerate(devices, 1):
        if not isinstance(device, dict):
            raise PlanError(f"Device {n} must be an object")
        device_id = device.get("id")
        if not isinstance(device_id, str) or not device_id.strip():
            raise PlanError(f"Device {n} needs a nonempty id")
        if device_id in device_ids:
            raise PlanError(f"Duplicate device id: {device_id}")
        device_ids.add(device_id)
        if not isinstance(device.get("name"), str) or not device["name"].strip():
            raise PlanError(f"Device {device_id} needs a name")

    test_ids: set[str] = set()
    for n, test in enumerate(tests, 1):
        if not isinstance(test, dict):
            raise PlanError(f"Test {n} must be an object")
        ident = test.get("id")
        if not isinstance(ident, str) or not ident.strip():
            raise PlanError(f"Test {n} needs a nonempty id")
        if ident in test_ids:
            raise PlanError(f"Duplicate test id: {ident}")
        test_ids.add(ident)
        if not isinstance(test.get("name"), str) or not test["name"].strip():
            raise PlanError(f"Test {ident} needs a name")
        if not isinstance(test.get("required"), bool):
            raise PlanError(f"Test {ident} needs a boolean required field")
        if test.get("outcome") not in VALID_OUTCOMES:
            raise PlanError(f"Test {ident} outcome must be PASS, FAIL, or NOT_RUN")
        if "device_id" in test and test["device_id"] not in device_ids:
            raise PlanError(f"Test {ident} references unknown device")
        evidence = test.get("evidence", "")
        if not isinstance(evidence, str):
            raise PlanError(f"Test {ident} evidence must be a string")
        if not data["simulation"] and test["outcome"] == "PASS" and not evidence.strip():
            raise PlanError(f"Live test {ident} cannot be marked PASS without an evidence reference")
    return data


def compile_report(plan: dict, *, timestamp: str | None = None) -> dict:
    validate_plan(plan)
    counts = Counter(t["outcome"] for t in plan["tests"])
    if counts["FAIL"]:
        status = "FAIL"
    elif any(t["required"] and t["outcome"] == "NOT_RUN" for t in plan["tests"]):
        status = "INCOMPLETE"
    else:
        status = "PASS"
    return {
        "schema_version": 1,
        "generated_at_utc": timestamp or datetime.now(timezone.utc).isoformat(),
        "site": plan["site"],
        "simulation": plan["simulation"],
        "source": "operator-supplied outcomes; no device data collected",
        "status": status,
        "summary": {outcome: counts[outcome] for outcome in ("PASS", "FAIL", "NOT_RUN")},
        "devices": plan["devices"],
        "tests": plan["tests"],
    }


def render_markdown(report: dict) -> str:
    lines = [
        f"# AV commissioning report — {report['site']}",
        "",
        f"**Source:** {'SIMULATION / DEMO' if report['simulation'] else 'OPERATOR-REPORTED / NOT INDEPENDENTLY VERIFIED'}",
        f"**Overall:** {report['status']}",
        f"**Generated (UTC):** {report['generated_at_utc']}",
        "",
        f"Pass: {report['summary']['PASS']} | Fail: {report['summary']['FAIL']} | Not run: {report['summary']['NOT_RUN']}",
        "",
        "| ID | Test | Required | Outcome | Evidence |",
        "|---|---|---|---|---|",
    ]
    for test in report["tests"]:
        cell = lambda x: str(x).replace("|", "\\|").replace("\n", " ")
        lines.append("| " + " | ".join(map(cell, [test["id"], test["name"], "Yes" if test["required"] else "No", test["outcome"], test.get("evidence", "") or "—"])) + " |")
    lines.extend(["", "_This report reflects recorded inputs, not an automatic hardware test._", ""])
    return "\n".join(lines)


def render_html(report: dict) -> str:
    e = lambda x: escape(str(x), quote=True)
    rows = "\n".join(
        "<tr>" + "".join(f"<td>{e(value)}</td>" for value in (
            t["id"], t["name"], "Yes" if t["required"] else "No", t["outcome"], t.get("evidence", "") or "—"
        )) + "</tr>" for t in report["tests"]
    )
    origin = "SIMULATION / DEMO" if report["simulation"] else "OPERATOR-REPORTED / NOT INDEPENDENTLY VERIFIED"
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>AV Commissioning Report</title>
<style>body{{font:16px system-ui,sans-serif;max-width:1080px;margin:40px auto;padding:0 20px;color:#172337;background:#f8fafc}}
header,.panel{{background:#fff;padding:24px;border:1px solid #dee5ed;border-radius:12px;margin:16px 0}}
h1{{margin:0 0 8px}}.status{{font-weight:800}}table{{width:100%;border-collapse:collapse;background:white}}
th,td{{border-bottom:1px solid #dee5ed;padding:12px;text-align:left;vertical-align:top}}th{{background:#edf2f7}}
small{{color:#596779}}.scroll{{overflow-x:auto}}.demo{{color:#9a3412;font-weight:750}}</style></head>
<body><header><h1>AV Commissioning Report</h1><p>{e(report['site'])}</p>
<p class="demo">{e(origin)}</p><p>Overall: <span class="status">{e(report['status'])}</span></p>
<small>Generated UTC: {e(report['generated_at_utc'])} · All outcomes are operator-supplied</small></header>
<section class="panel">PASS: {report['summary']['PASS']} · FAIL: {report['summary']['FAIL']} · NOT RUN: {report['summary']['NOT_RUN']}</section>
<section class="panel scroll"><table><thead><tr><th>ID</th><th>Test</th><th>Required</th><th>Outcome</th><th>Evidence</th></tr></thead>
<tbody>{rows}</tbody></table></section><small>Offline-generated report; no network or hardware polling performed.</small></body></html>'''


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True, help="Input JSON plan with operator-supplied outcomes")
    parser.add_argument("--out", type=Path, default=Path("evidence/commissioning"), help="Output directory")
    args = parser.parse_args(argv)
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8-sig"))
        report = compile_report(plan)
    except (OSError, json.JSONDecodeError, PlanError) as exc:
        print(f"Invalid plan: {exc}", file=sys.stderr)
        return 2
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    (args.out / "report.md").write_text(render_markdown(report), encoding="utf-8")
    (args.out / "report.html").write_text(render_html(report), encoding="utf-8")
    print(f"{report['status']} — {report['summary']} — {args.out.resolve()}")
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
