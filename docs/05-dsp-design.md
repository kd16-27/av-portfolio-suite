# DSP Design Narrative

## Processing chain

1. Microphone input and appropriate high-pass filtering
2. Input gain established from actual speech level without clipping
3. Acoustic echo cancellation using far-end/program return as reference
4. Light corrective EQ based on measurement, favoring cuts over broad boosts
5. Gating/automixing with sensible NOM behavior
6. Matrix routing to far end, record feed, reinforcement, and test outputs
7. Output EQ, delay alignment, and protective limiting

## Initial design worksheet

| Parameter | Initial value | Actual measured value | Evidence |
|---|---:|---:|---|
| Mic high-pass filter | 100 Hz | TBD | DSP screenshot |
| AEC tail length | Platform default | TBD | DSP screenshot/test call |
| Nominal input peak | −18 to −12 dBFS | TBD | Meter screenshot |
| Loudspeaker delay offset | 16.00 ms example | TBD | Calculation/measurement |
| Limiter threshold | Manufacturer-dependent | TBD | Amp/speaker data |
| Noise floor | Target ≤ NC-30/35 context-dependent | TBD | Measurement |

## Verification

- Confirm AEC reference contains every signal acoustically reproduced in the room.
- Confirm local microphones are not routed back to local reinforcement unless designed intentionally.
- Test double-talk, far-end interruption, soft and loud talkers, and silence.
- Verify every input/output label and mute state.
- Save a baseline preset and exported configuration after validation.

