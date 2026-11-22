# D10 PBS for the next stage
Role: Project Manager   Station: Plan   Trigger: Needs confirmed for the next stage; or an escape routed to the next PBS
Inputs: [need-register](../../assets/contracts/need-register.schema.json), `baseline.yaml`, [mandate](../../assets/contracts/mandate.schema.json)
Outputs: [product-breakdown](../../assets/contracts/product-breakdown.schema.json) (author)

```yaml
needs:
  - capability: record-store
    usage: "write plans/<stage>/pbs.yaml"
    quality: [traceability]
  - capability: schema-validate
    usage: "the PBS contract"
    quality: [fail closed]
```

Products, never activities (I1): the PBS is what the stage will make.

## Steps

1. Break the stage's confirmed needs into products, top-down. Children cover 100% of their parent.
2. Give each leaf a pack product type and its channels; every node cites at least one need.
3. Plan only this stage; later stages stay at mandate level.

## Done means

- The PBS passes its contract.
- Every confirmed need for the stage is cited by some node.
- No node is an activity (a verb phrase).

## Deviations from the standard job

- None
