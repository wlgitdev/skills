# D28 Match a report to a cell
Role: QC Analyst   Station: Line   Trigger: A played-back in-use report
Inputs: the report, cells, `baseline.yaml`
Outputs: [escape](../../assets/contracts/escape.schema.json)

```yaml
needs:
  - capability: work-tracker
    usage: "link the escape to its item or need"
    quality: [auditability]
```

Matching to a cell says whether the line built it wrong or never planned it.

## Steps

1. Find the cell the report is about.
2. Cell exists → rework: the item is returned to the finding's origin (T21).
3. No cell → escape, origin Plan, qualifier Missing, routed to the next PBS (D10).
4. A repeat on the same profile row or cause class → exception (`repeat-escape`).

## Done means

- The escape passes its contract with route set.

## Deviations from the standard job

- None
