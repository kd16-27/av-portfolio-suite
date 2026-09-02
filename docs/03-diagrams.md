# Architecture and Signal Flow

GitHub renders these Mermaid diagrams directly.

## Functional architecture

```mermaid
flowchart TD
  SRC["Room PC / BYOD"] --> ENC["AV Encoder"]
  ENC --> SW["Managed AV Switch"]
  SW --> DEC["Display Decoders"]
  DEC --> DSPY["Dual Displays"]
  SW --> CTRL["Control + Monitoring"]
  MIC["Ceiling Microphones"] --> DSP["Audio DSP / AEC"]
  DSP --> AMP["Amplifier"] --> SPK["Ceiling Speakers"]
```

## Network segmentation

```mermaid
flowchart TD
  CORE["Managed AV Switch"]
  CORE --> V10["VLAN 10 · Control"]
  CORE --> V20["VLAN 20 · Video"]
  CORE --> V30["VLAN 30 · Audio"]
  CORE --> V40["VLAN 40 · Management"]
  V10 --> UI["Touch Panel"]
  V20 --> AVOIP["Encoders / Decoders / Camera"]
  V30 --> AUDIO["DSP / Network Microphones"]
  V40 --> MON["Monitoring Server"]
```

## Conference audio flow

```mermaid
flowchart LR
  MICS["Mic Arrays"] --> AEC["AEC"] --> AMX["Automixer"] --> FAR["Far End"]
  FARIN["Far-End Return"] --> MIX["Program Mix"] --> LIMIT["Limiter"] --> AMP["Amplifier"] --> SPK["Speakers"]
  FARIN -. "AEC reference" .-> AEC
```

## Troubleshooting logic

```mermaid
flowchart TD
  START["Confirm symptom + scope"] --> POWER["Power / link / reachability"]
  POWER --> SIGNAL["Trace signal one boundary at a time"]
  SIGNAL --> CONFIG["Compare route / EDID / HDCP / DSP state"]
  CONFIG --> FIX["Apply one controlled change"]
  FIX --> VERIFY["Retest + monitor + document"]
```

