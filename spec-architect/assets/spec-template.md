---
status: not-started
status_note: ""
updated: DD/MM/YYYY
accountable: <one person who signs off every proof>
---
# <Spec title>

## Plan at a glance

Size: <time range for one person with AI guidance>, assuming <what the estimate rests on>.

```mermaid
flowchart TD
  subgraph MVP["MVP: walking skeleton"]
    P1[P1 <component>] --> P2[P2 <component> ✔ works end to end]
  end
  subgraph REF["Refinement: thickening"]
    P3[P3 <component or quality>]
  end
  P2 --> P3
  classDef mvp fill:#d6f5d6,stroke:#2e7d32
  classDef ref fill:#e3ecfa,stroke:#1565c0
  classDef benched stroke-dasharray:5 5,opacity:0.6
  class P1,P2 mvp
  class P3 ref
```

```mermaid
journey
  title <Spec title>, from <reader>'s side
  section P1 <component>
    <what the reader does>: 2: <reader>
    <what the reader sees: the proof>: 4: <reader>
  section P2 <component>
    <end-to-end proof>: 5: <reader>
```

## MVP: walking skeleton

### P1 · MVP · Must · <component>

```yaml
phase: P1
band: mvp
moscow: must
status: not-started
responsible: <who does the work>
component: <component>
depends_on: []
unblocks: [P2]
requirements:
  - <verb>: <what it does or provides>
acceptance:
  - given <state>, when <event>, then <observable result>
proof:
  start: "<how to bring it to life, or: already in place; no action>"
  drive: "<what to do to it, with tools the reader already has>"
  observe: "<what must be seen>"
  proves: "<what that establishes for later phases>"
```

<Zoom diagram here if this phase crosses lanes>

#### P1 handoff

```yaml
handoff: P1
to: <who picks it up>
situation: "not started"
background: "<what earlier phases proved, in facts>"
assessment: ""
recommendation: "<the very next step>"
inputs:
  - this phase's heading and YAML
done_when: "the P1 proof has been observed by the accountable person"
```

### P2 · MVP · Must · <component>

<Same blocks as P1. Its proof is the first end-to-end run.>

## Refinement: thickening

### P3 · Refinement · Should · <component or quality>

<Same blocks as P1, plus in the phase YAML:>

```yaml
thickens: P2
proof:
  regression: "re-run the MVP end-to-end proof from P2"
```

## Parked: won't have this time

- <item>: <one-line reason>

## Reachability check

| Affordance | Introduced in | Backing capability | Backing capability lands in |
|---|---|---|---|
