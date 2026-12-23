# Multicast capacity planning

The offline planner extends the suite's original aggregate bandwidth calculation with per-source and per-receiver link loads, mixed source bitrates, explicit group subscriptions, and a separately reported trunk budget.

## Run the fictional demonstration

From the repository root:

```sh
python3 calculations/multicast_budget.py
python3 -m unittest discover -s tests -p 'test_multicast_budget.py' -v
```

The included scenario is a hypothetical two-switch AV-over-IP network: 12 sources at 600 Mb/s each, a 10 Gb/s trunk and 24 receiver ports at 1 Gb/s each. Receivers each subscribe to one group across six distinct groups; the other six groups have no downstream listeners. Overhead is set to zero to make the arithmetic visible.

| Quantity | Offered payload before drops |
| --- | ---: |
| All source ports, combined | 7.2 Gb/s |
| Inter-switch trunk | 3.6 Gb/s |
| All receiver ports, combined | 14.4 Gb/s |
| Busiest individual receiver port | 0.6 Gb/s |

The trunk transports each requested group once. Switch B replicates the relevant group on each subscribed receiver port. Aggregate receiver egress is not a single link, so comparing its total directly with the trunk capacity would be incorrect. No individual link is saturated in this scenario; this does not establish switch-fabric capacity.

## Supply a different fictional or authorized design

Save an input such as the following locally, for example as `plan.json`:

```json
{
  "sources": {
    "presentation": {"rate_mbps": 600, "capacity_mbps": 1000},
    "camera": {"rate_mbps": 400, "capacity_mbps": 1000},
    "auxiliary": {"rate_mbps": 250, "capacity_mbps": 1000}
  },
  "receivers": {
    "display-a": {"groups": ["presentation", "camera"], "capacity_mbps": 1000},
    "display-b": {"groups": ["presentation"], "capacity_mbps": 1000}
  },
  "trunk_capacity_mbps": 10000,
  "overhead_percent": 0
}
```

```sh
python3 calculations/multicast_budget.py plan.json
```

Each source represents one distinct group and a separate encoder link. Each receiver represents a separate physical receiving port; more than one group may be requested. Use an empty group list for an idle receiver. The planner rejects unknown or repeated group IDs within a receiver's subscriptions.

The JSON report identifies the distinct subscribed groups crossing the trunk, payload and budget values, utilization, headroom, each source/receiver port, and the lists of oversubscribed or exactly-at-capacity links. An at-capacity link has no modeled headroom. A valid oversubscribed design is reported, not treated as malformed input; exit code 2 means invalid input. The optional overhead percentage is a planning uplift applied to offered payload on each modeled link; it is not a protocol-specific wire-rate model. All rates and capacities use decimal Mb/s.

## Boundaries

This intentionally models a single trunk, one source port per group on switch A, stable known memberships on switch B, and no other consumers or paths. The tool does not model multicast control exchanges, flooding, separate VLANs, link aggregation, oversubscription inside switching fabrics, burst behavior, QoS, actual protocol overhead or hardware performance. It does not send traffic, inspect devices, or collect telemetry. Actual engineering acceptance requires confirmed endpoint rates, switch specifications, overhead and resource margins, plus appropriate commissioning measurements. The examples in this guide contain no real customer or personal infrastructure topology.
