# Troubleshooting Scenarios

Use safe simulations or lab equipment you own/are authorized to configure. Capture your diagnosis, evidence, controlled change, and verification.

## Scenario 1: Decoder latency alarm

**Injection:** Use the dashboard's “Inject fault” button.  
**Hypothesis order:** endpoint process/load → physical/link errors → switch congestion → multicast configuration → upstream source.  
**Evidence:** dashboard screenshot, switch-counter mockup or lab output, written root-cause reasoning.  
**Success:** explain why high latency is a symptom, not automatically proof of network congestion.

## Scenario 2: Video on one display only

1. Confirm source output and whether the failure follows source, route, decoder, cable, or display.
2. Compare decoder subscription, scaler, EDID, and HDCP state.
3. Swap one boundary at a time; avoid changing several variables simultaneously.
4. Retest original and alternate source, then document the confirmed failed layer.

## Scenario 3: Far end hears echo

1. Confirm which party hears echo.
2. Check that the AEC reference includes all local loudspeaker program/return signals.
3. Inspect accidental local microphone reinforcement and duplicate audio paths.
4. Check gain structure, nonlinear processing, acoustic conditions, and AEC convergence.
5. Verify with double-talk and multiple seats.

## Scenario 4: Network audio clock instability

1. Identify elected leader/master and clock domain.
2. Review QoS, latency, packet errors, and redundant-network topology.
3. Check sample-rate compatibility and unintended multiple paths.
4. Make one change, observe stability, and preserve logs.

## Incident record template

| Field | Entry |
|---|---|
| Symptom and user impact | TBD |
| Scope | TBD |
| Last known good | TBD |
| Evidence gathered | TBD |
| Hypotheses tested | TBD |
| Root cause | TBD |
| Corrective action | TBD |
| Verification | TBD |
| Preventive action | TBD |

