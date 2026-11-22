# D18 Go or kill
Role: Project Sponsor   Station: Accept   Trigger: A stage report with a recommendation
Inputs: [stage-report](../../assets/contracts/stage-report.schema.json)
Outputs: go or kill on the stage's items, pins in [project-profile](../../assets/contracts/project-profile.schema.json)

```yaml
needs:
  - capability: work-tracker
    usage: "accept or withdraw the stage's items"
    quality: [auditability]
  - capability: notify
    usage: "tell the line the decision"
    quality: [delivery-assurance]
```

Management by exception (I8): one decision per stage, not per item.

## Steps

1. Go → every item in Awaiting stage acceptance moves to Done (T18). Kill → Withdrawn (T19).
2. Upgrade pins if you want them; this is the only point they change.

## Done means

- Every item in Awaiting stage acceptance has left it.
- The decision and any pin changes are recorded with date.

## Deviations from the standard job

- Accepts per stage, never per item.
