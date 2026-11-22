# D34 Sign method and competence actions
Role: Process Owner   Station: Line   Trigger: Method or competence proposals
Inputs: `registers/lessons.yaml`
Outputs: signed actions, profile rows, bar changes

```yaml
needs:
  - capability: record-store
    usage: "write the signed actions"
    quality: [integrity]
```

Method and competence are the line's own causes; their owner fixes the line, not the item.

## Steps

1. Accept, change or refuse each proposal, with reason.
2. A change to a bar you are measured against needs the Sponsor's co-signature.
3. Accepted changes go into the next line release (D37).

## Done means

- Every proposal has a decision; co-signs present where required.

## Deviations from the standard job

- None
