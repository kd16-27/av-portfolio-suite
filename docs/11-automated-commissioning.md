# Automated AV commissioning reports (MVP)

A local-first, standard-library Python app. It transforms **operator-entered** test outcomes into a validated JSON summary, a Markdown handoff, and an HTML report. It does not probe, control, or access any AV equipment or networks.

## Quick start on a Mac

```bash
cd ~/Projects/av-portfolio-suite
python3 -m unittest discover -s tests -v
python3 -m commissioning.engine --plan configs/commissioning-sample.json --out evidence/commissioning
open evidence/commissioning/report.html
```

The sample deliberately includes an injected FAIL and a NOT_RUN. Exit code **1** is expected; it proves the tool detects incomplete/failed test results. An invalid plan exits **2**. All required tests passing with no failures exits **0**.

## Schema / guardrails

A JSON plan requires `site` (string), `simulation` (boolean), nonempty `devices` and `tests` arrays. Devices require unique `id` and `name`. Tests require unique `id`, `name`, boolean `required`, `outcome` (`PASS`, `FAIL`, `NOT_RUN`), optionally `device_id`, and string `evidence`.

- `simulation: true`: unmistakable demo labeling in reports.
- `simulation: false`: outcomes remain **operator-reported**, and any `PASS` requires an evidence reference. The tool does **not** independently verify that evidence.
- Do not include classified data, site IPs, credentials, facility names, real customer logs, or production control details in a public repo.
- Make a **new** input plan with original, fictional values for publishing; keep any approved internal evidence in approved internal systems.

## Next engineering milestones

1. Introduce independent, opt-in, read-only adapters for supported lab hardware in an isolated/authorized network.
2. Link reports to approved equipment inventory and commissioning checklists.
3. Add PDF export, document versioning, and reviewer sign-off (without pretending approvals occurred).
