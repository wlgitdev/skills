# D24 Classify by rule
Role: QC Analyst   Station: Check   Trigger: A new finding
Inputs: [finding](../../assets/contracts/finding.schema.json), the charter's classification rules
Outputs: [finding](../../assets/contracts/finding.schema.json) (classified)

```yaml
needs:
  - capability: work-tracker
    usage: "set the finding's fields and the item's route"
    quality: [auditability]
```

Classification by rule keeps judgement for the findings that need it.

## Steps

1. Apply the [classification rules](../charter.md#classification) in order.
2. Set origin, should_catch, found_at, qualifier, cause class and holder.
3. No cell → D25. Defect → the item is returned to its origin (T13, T15, T17).

## Done means

- Every finding has every field set, or is waiting at D25.

## Deviations from the standard job

- Never judges a finding with no cell.
