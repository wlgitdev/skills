# D17 Stage report and recommendation
Role: Project Manager   Station: Line   Trigger: Stage report data ready
Inputs: [stage-report](../../assets/contracts/stage-report.schema.json), [mandate](../../assets/contracts/mandate.schema.json)
Outputs: [stage-report](../../assets/contracts/stage-report.schema.json) (with recommendation)

```yaml
needs:
  - capability: record-store
    usage: "write reports/<stage>.yaml"
    quality: [traceability]
```

The Sponsor gets one recommendation with its reason.

## Steps

1. Recommend go, kill or exception, with one paragraph of reason.
2. Propose the next stage's scope and any pin upgrades.

## Done means

- The report passes its contract with a recommendation and reason.

## Deviations from the standard job

- None
