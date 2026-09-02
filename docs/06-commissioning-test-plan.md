# FAT/SAT Commissioning Test Plan

Record actual observations. Do not mark a result passed until you execute it.

| ID | Test | Method | Acceptance criterion | Result | Evidence |
|---|---|---|---|---|---|
| P-01 | Power and grounding | Inspect and measure | Correct circuits; no unsafe condition | TBD | Photo/notes |
| N-01 | Device reachability | Ping/API poll all endpoints | 100% expected devices reachable | TBD | Export |
| N-02 | VLAN isolation | Attempt allowed/denied flows | Matches policy matrix | TBD | Packet capture |
| N-03 | Multicast stability | Route streams to both decoders | Stable video; no flooding to unrelated ports | TBD | Switch counters |
| V-01 | BYOD HDMI/USB-C | Test supported resolutions | Stable image and audio | TBD | Photo/video |
| V-02 | EDID/HDCP recovery | Disconnect/reconnect and change source | Returns without power cycle | TBD | Test log |
| A-01 | Gain structure | Speak at normal/loud levels | No clipping; target operating range reached | TBD | Meter capture |
| A-02 | AEC/double talk | Conduct far-end test call | No objectionable echo or pumping | TBD | Recording/notes |
| A-03 | Speaker coverage | Measure representative seats | Consistent level within design tolerance | TBD | Measurement sheet |
| C-01 | One-touch start | Execute from idle state | Ready within 30 seconds | TBD | Timed video |
| C-02 | Failure recovery | Reboot one endpoint | Defined state restored automatically | TBD | Event log |
| M-01 | Dashboard alarm | Inject simulated/real safe fault | Alarm and incident appear | TBD | Screenshot |
| S-01 | Credential review | Check device configurations | No defaults; least privilege documented | TBD | Sanitized checklist |

## Closeout

- [ ] Resolve or formally accept every defect
- [ ] Export final DSP, control, switch, and endpoint configurations
- [ ] Capture firmware and software versions
- [ ] Update as-built signal flow, IP schedule, BOM, and labels
- [ ] Deliver operational and administrator training
- [ ] Record warranty/support and escalation contacts privately

