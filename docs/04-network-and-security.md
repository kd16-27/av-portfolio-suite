# Network and Security Plan

## VLANs

| VLAN | Name | Subnet | Purpose | Multicast |
|---:|---|---|---|---|
| 10 | AV-CONTROL | 10.20.10.0/24 | Touch panels and control processors | Normally no |
| 20 | AV-VIDEO | 10.20.20.0/24 | Encoders, decoders, cameras | Yes; IGMP enabled |
| 30 | AV-AUDIO | 10.20.30.0/24 | DSP and network audio endpoints | As required |
| 40 | AV-MGMT | 10.20.40.0/24 | Monitoring and administrative access | No |

## Switching intent

- Enable IGMP snooping on the media VLAN and designate one querier.
- Validate fast-leave behavior only where one receiver exists on a port.
- Prioritize clock/audio traffic according to the selected platform's documented QoS markings.
- Disable unused switch ports and place them in an unused VLAN.
- Use descriptive port labels and export the final switch configuration.
- Monitor interface errors, discards, utilization, PoE draw, and link changes.

## Least-privilege policy intent

| Source | Destination | Permit | Reason |
|---|---|---|---|
| AV-MGMT | All AV VLANs | HTTPS/SSH/SNMP/API as specifically required | Administration and monitoring |
| AV-CONTROL | AV devices | Only documented control ports | Room operation |
| AV-VIDEO | AV-VIDEO | Required media/control groups | Media transport |
| AV-AUDIO | AV-AUDIO | Required audio/clock flows | Network audio |
| User network | AV devices | Deny by default; allow approved meeting services | Reduce attack surface |

## Hardening checklist

- Change default credentials and use unique managed secrets.
- Disable Telnet, HTTP, discovery services, and unused APIs when possible.
- Use HTTPS, SSH, SNMPv3, NTP, centralized logs, and role-based accounts.
- Record firmware versions and verify signed/vendor-approved updates.
- Back up configurations and test restoration.
- Never publish real IPs, credentials, customer names, room drawings, or government-site data in this portfolio.

