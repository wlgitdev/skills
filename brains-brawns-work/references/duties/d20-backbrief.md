# D20 Backbrief
Role: Technician   Station: Do   Trigger: An item in Backbriefing
Inputs: [work-package](../../assets/contracts/work-package.schema.json)
Outputs: [backbrief](../../assets/contracts/backbrief.schema.json)

```yaml
needs:
  - capability: work-tracker
    usage: "record the backbrief on the item"
    quality: [auditability]
  - capability: agent-runtime
    usage: "start with the package and its inputs only"
    quality: [isolation]
    when: agent
```

Saying back what you will do, before doing it, catches a misread package at the cheapest point (mission command).

## Steps

1. Restate the intent, the steps you'll take and the cells you'll cover, in your own words.
2. Compare with the package. Match → T8. A mismatch or an open question → fail closed: `input` (the package is wrong or missing something) → D19; `method` (the design doesn't say how) → D14 (T9).

## Done means

- A backbrief passes its contract, with result and, for a mismatch, its kind.

## Deviations from the standard job

- Never resolves a mismatch yourself.
