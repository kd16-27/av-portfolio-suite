# Interview Explanation Guide

## 60-second project explanation

“I designed a vendor-neutral networked AV conference-room lab and documented it from requirements through commissioning. I separated control, video, audio, and management traffic; calculated bandwidth and PoE reserve; planned an AEC/automixer DSP chain; created functional and network signal-flow diagrams; and built a browser dashboard that turns device telemetry into health and incident information. I also wrote repeatable acceptance tests and troubleshooting exercises. The telemetry is intentionally labeled as simulated, while my repository separates the tests I personally execute and the evidence I capture.”

## Questions you should be ready to answer

### Why separate VLANs?

To limit broadcast/multicast scope, apply different QoS and access policies, make troubleshooting clearer, and reduce unnecessary reachability. VLANs do not create security by themselves; routing and ACL policy must enforce it.

### Why a 20% bandwidth figure?

It is a stated planning assumption covering protocol and operational headroom, not a universal standard. I would replace it with manufacturer/network requirements and observed utilization for a real design.

### Why IGMP?

Multicast AV streams should reach subscribed receiver ports instead of flooding all ports. Snooping observes membership; a querier maintains group membership when no multicast router provides queries.

### How did you approach DSP?

I began with correct gain structure and routing, used a far-end reference for AEC, applied high-pass filtering and measurement-driven EQ, used automixing for multiple microphones, and reserved limiting for equipment protection. I would tune against actual acoustics rather than copy preset values.

### What did the dashboard teach you?

Raw reachability is not enough. Operations teams need severity, trend, affected signal path, incident context, and an actionable next step. The current adapter simulates telemetry, making the interface testable without falsely claiming access to production devices.

## STAR framework prompt

- **Situation:** A 12-person room needed repeatable hybrid operation and support visibility.
- **Task:** Produce a complete, secure, testable conceptual design.
- **Action:** Explain requirements, architecture, calculations, dashboard, tests, and one fault diagnosis.
- **Result:** State only personally measured outcomes: test pass count, recovery time, defects found, and improvements made.

## Avoid overstating

Say “designed,” “simulated,” “tested in my lab,” or “documented” precisely. Do not say “deployed,” “commissioned for a customer,” or cite performance figures unless you actually performed and recorded that work.

