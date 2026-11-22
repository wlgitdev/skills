# D35 Review bindings
Role: Platform Engineer   Station: Line   Trigger: A stage closes with tooling or environment causes above tolerance; time in station above tolerance; every N stages; a newer product found
Inputs: `stack.yaml`, findings and time per capability
Outputs: [adr](../../assets/contracts/adr.schema.json)s, `stack.yaml`

```yaml
needs:
  - capability: inspection
    usage: "carry out the conformance suites"
    quality: [reliability]
```

Bindings decay; reviewing them on evidence keeps the stack honest.

## Steps

1. Sweep for alternatives: search product registries, published comparisons and the capability's own ecosystem for newer products, and list each with its source.
2. Candidate → assess; pass the conformance suite in a trial project; write the ADR.
3. Switch at a stage boundary: the candidate to adopt, the old product to hold.

## Done means

- Every reviewed binding has an ADR with its conformance run.
- No binding changed mid-stage.

## Deviations from the standard job

- Binds or swaps only with an ADR.
