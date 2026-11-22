# D22 Gate
Role: QC Inspector   Station: Check   Trigger: An item in Gating
Inputs: [work-package](../../assets/contracts/work-package.schema.json), the work
Outputs: [inspection-record](../../assets/contracts/inspection-record.schema.json), [finding](../../assets/contracts/finding.schema.json) per failed point

```yaml
needs:
  - capability: inspection
    usage: "carry out, sign and record every point"
    quality: [reliability]
```

Checks by rule first: cheap, and never tired. Each check is a hold, witness or review point, carried out by code, a person or both (Inspection and Test Plan).

## Steps

1. Carry out every done-means check and every pack gate: hold points stop the work until signed; witness points need the notice the plan requires; review points check the records.
2. Record each point's result and evidence in the inspection record.
3. Run `scripts/gate.py --package P --record R`. Green → T12. Red → one finding per failed or missing point, `unclassified`, linked to its cell and check, for D24.

## Done means

- Every point in the package has a recorded result with evidence; none skipped.
- Every hold point is signed.

## Deviations from the standard job

- Judges nothing.
