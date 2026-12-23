# Networked AV Conference Room + Health Monitor

Portfolio lab by Kaden Diaz. This project demonstrates requirements analysis, AV signal-flow design, DSP planning, AV-over-IP networking, engineering calculations, commissioning, troubleshooting, and operational monitoring.

> Portfolio integrity: the included device data and test results are simulations until you execute the lab. Replace every `TBD`, capture your own screenshots, and commit your actual results before publishing.

## Business scenario

Design and validate a secure 12-person hybrid conference room supporting local presentation, BYOD USB-C/HDMI, Teams/Zoom meetings, dual displays, camera tracking, ceiling microphones, program audio, assisted listening readiness, and remote health monitoring.

## Deliverables

- Interactive room-health dashboard in `dashboard/`
- System architecture and signal-flow diagrams in `docs/03-diagrams.md`
- Basis of design, network plan, DSP plan, BOM, and security notes
- Python calculators for bandwidth, storage, PoE, display sizing, and audio delay
- Automated calculation tests
- FAT/SAT commissioning procedure and troubleshooting scenarios
- Evidence checklist and interview explanation guide
- Mac setup and GitHub publishing instructions

## Quick start on macOS

```bash
cd av-portfolio-suite
python3 -m http.server 8000
```

Open <http://localhost:8000/dashboard/>. In another Terminal tab:

```bash
python3 calculations/engineering_calcs.py
python3 -m unittest discover -s tests -v
```

## Multicast capacity planner

Model distinct multicast groups crossing a single trunk, propagation to subscribed receiver ports, mixed source bitrates and per-link capacity. The demonstration uses fictional inputs and needs no network connection or external Python dependencies.

```bash
python3 calculations/multicast_budget.py
```

See [multicast capacity planning](docs/multicast-capacity.md) for the worked example, JSON input format, verification commands and scope limitations.

## Design assumptions

| Item | Assumption |
|---|---|
| Room | 24 ft × 18 ft × 10 ft; 12 seats |
| Displays | Two 75-inch 4K commercial displays |
| Sources | Room PC, USB-C/HDMI BYOD, wireless presentation |
| Video | AV-over-IP endpoints on a dedicated media VLAN |
| Audio | Two ceiling microphone arrays, DSP with AEC/automixer, 4 ceiling speakers |
| Control | Touch panel plus device monitoring API |
| Network | Managed PoE+ switch; IGMP snooping/querier; QoS; separated VLANs |
| Monitoring | Simulated polling in this version; adapters can later connect to real APIs/SNMP |

## Repository map

```text
dashboard/       Interactive operational dashboard
calculations/    Reproducible engineering calculations
configs/         Address/VLAN and room configuration samples
docs/            Complete design and validation package
evidence/        Your screenshots and actual test exports
tests/           Automated calculation tests
```

## What this proves

This project demonstrates a documented engineering process, not possession of specific manufacturer credentials. It intentionally separates design assumptions, simulations, and personally executed evidence.

