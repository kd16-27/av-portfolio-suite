# Conceptual Bill of Materials

Replace generic descriptions with actual manufacturer models only after checking current specifications, compatibility, availability, and organizational standards.

| Qty | Functional item | Minimum selection criteria | Design purpose |
|---:|---|---|---|
| 2 | 75-inch commercial 4K display | 16/7 rating, control API, 3-year warranty | People and content views |
| 1 | Managed PoE+ switch | IGMP, querier, QoS, ≥200 W PoE budget, 10 Gb uplink | AV transport and power |
| 3 | AV-over-IP decoder | HDCP/EDID management, API, scaler | Two displays plus spare/lab endpoint |
| 2 | AV-over-IP encoder | HDMI/USB-C input, multicast support | BYOD and room PC sources |
| 1 | Audio DSP | ≥12×8 I/O, AEC, automixer, Dante/AES67 | Conferencing audio |
| 2 | Ceiling microphone array | Network audio, mute indication | Participant pickup |
| 1 | 4-channel amplifier | Sized after loudspeaker/tap calculation | Speaker power |
| 4 | Ceiling loudspeaker | Appropriate coverage angle and transformer taps | Even listening coverage |
| 1 | PTZ tracking camera | USB or network video, presets, control API | Far-end video |
| 1 | Touch panel | PoE, accessible interface, secure management | User control |
| 1 | UPS | Network-manageable, runtime sized after load survey | Controlled shutdown/resilience |
| 1 lot | Cabling/accessories | Certified Category cable, HDMI, USB, labels, strain relief | Installation |

## BOM validation checklist

- [ ] Confirm interoperability and supported firmware matrix
- [ ] Verify switch throughput, PoE class, and power budget
- [ ] Validate HDCP versions and EDID strategy end to end
- [ ] Check camera field of view at actual mounting distance
- [ ] Run loudspeaker coverage and amplifier loading calculations
- [ ] Confirm rack units, ventilation, service clearance, and UPS load
- [ ] Add spares, licenses, warranty/support, freight, and consumables

