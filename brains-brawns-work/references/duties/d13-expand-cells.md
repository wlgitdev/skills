# D13 Expand cells
Role: Estimator   Station: Plan   Trigger: The model diff is resolved
Inputs: author [product-breakdown](../../assets/contracts/product-breakdown.schema.json), [project-profile](../../assets/contracts/project-profile.schema.json), the pack's profiles, approved cell-omission [exception](../../assets/contracts/exception.schema.json)s
Outputs: [cell](../../assets/contracts/cell.schema.json) list

```yaml
needs:
  - capability: schema-validate
    usage: "the cells contract"
    quality: [correctness]
```

Completeness by default (I2): every cell the profiles imply exists unless the Sponsor signed it away.

## Steps

1. Run `scripts/expand.py` with the PBS, profile, pack and approved exceptions.
2. A cell you think shouldn't exist → exception (`cell-omission`) naming it; it stays until approved.

## Done means

- Every leaf product's cells are listed; excepted cells name their exception.

## Deviations from the standard job

- Never leaves a cell out on its own judgement.
