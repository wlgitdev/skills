# D33 Propose corrective actions
Role: Project Manager   Station: Line   Trigger: A stage or project closes
Inputs: `registers/quality.yaml`, the stage report
Outputs: corrective action proposals in `registers/lessons.yaml`

```yaml
needs:
  - capability: record-store
    usage: "write the lessons register"
    quality: [traceability]
```

Each cause class has its own owner (I9); a proposal goes to the right one.

## Steps

1. Group the stage's findings and escapes by cause class.
2. For each class above tolerance or repeated, propose one action for its [corrective owner](../charter.md#cause-classes).

## Done means

- Every repeated cause class has a proposal naming its owner.

## Deviations from the standard job

- Proposes; signs none.
