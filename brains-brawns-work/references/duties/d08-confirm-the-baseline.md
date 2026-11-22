# D8 Confirm the baseline
Role: Project Sponsor   Station: Plan   Trigger: An unconfirmed baseline
Inputs: `baseline.yaml`
Outputs: `baseline.yaml` (confirmed)

```yaml
needs:
  - capability: record-store
    usage: "write the confirmation"
    quality: [integrity]
```

Plans start from the baseline, so the Sponsor confirms it describes what exists.

## Steps

1. Spot-check it against what you know exists; answer any convention exceptions.
2. Confirm it.

## Done means

- `baseline.yaml` is confirmed, with date.

## Deviations from the standard job

- None
