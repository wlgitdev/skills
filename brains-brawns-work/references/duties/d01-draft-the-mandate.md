# D1 Draft the mandate
Role: Project Manager   Station: Line   Trigger: A project is proposed
Inputs: the proposal
Outputs: [mandate](../../assets/contracts/mandate.schema.json)

```yaml
needs:
  - capability: record-store
    usage: "write mandate.yaml; one version per draft"
    quality: [integrity]
```

The mandate is the root every need, product and tolerance traces to.

## Steps

1. Write `mandate.yaml`: objectives, scope in and out, constraints, stage budget.
2. Propose tolerances; leave a field at the [charter's defaults](../charter.md#default-tolerances) unless the proposal gives a reason to differ.
3. Validate against the contract; hand to the Sponsor (D2).

## Done means

- `mandate.yaml` passes the mandate contract, unsigned.
- Every objective is a result, not an activity.

## Deviations from the standard job

- None
