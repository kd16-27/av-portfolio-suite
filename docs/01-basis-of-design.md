# Basis of Design

## Objective

Provide a reliable, supportable 12-person hybrid meeting environment. A user must be able to begin a local or remote meeting from the touch panel, share content from USB-C or HDMI, hear far-end and program audio clearly, and obtain consistent camera/microphone coverage.

## Functional requirements

| ID | Requirement | Acceptance criterion |
|---|---|---|
| FR-01 | Start meeting from touch panel | Core room state established within 30 seconds |
| FR-02 | Present USB-C or HDMI content | Both displays show stable 4K/30 or 1080p/60 image |
| FR-03 | Support Teams and Zoom | Far-end audio/video verified in a test call |
| FR-04 | Provide intelligible speech | No audible echo; even microphone coverage; target STI ≥0.60 if measured |
| FR-05 | Recover from common faults | Technician isolates a defined injected fault within 10 minutes |
| FR-06 | Remote health visibility | Dashboard shows reachability, state, latency, and active incident |
| FR-07 | Secure operation | AV VLANs restricted by least-privilege ACLs and documented ports |

## Nonfunctional requirements

- Critical devices receive documented static addresses or DHCP reservations.
- Configurations are backed up after acceptance.
- Switch PoE capacity includes at least 20% design reserve.
- Multicast video design uses IGMP snooping and an explicitly assigned querier.
- All documentation avoids real customer, government, credential, or protected system information.

## Assumptions and exclusions

This is a vendor-neutral portfolio simulation. Product selection, cable pathways, acoustical measurements, code compliance, and final construction details require an actual site survey. No claim of real deployment is made.

## Engineering decisions

1. Separate control, video, and audio VLANs reduce broadcast scope and allow targeted policy/QoS.
2. A DSP with AEC and automixing supports duplex conferencing and consistent microphone behavior.
3. Dual displays allow simultaneous people/content layouts.
4. The dashboard converts raw device state into operations-focused health and incident information.

