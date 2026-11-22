# D21 Do the work
Role: Technician   Station: Do   Trigger: An item in In work
Inputs: [work-package](../../assets/contracts/work-package.schema.json)
Outputs: the product, done-means evidence

```yaml
needs:
  - capability: record-store
    usage: "store the done-means evidence"
    quality: [traceability]
  - capability: model-routing
    usage: "the Technician's tier"
    quality: [cost-control]
    when: agent
```

Brains plan once; brawns do (I7). The pack capabilities this needs are the package's own `needs:`.

## Steps

1. Do the work exactly as the package says.
2. Run each done-means check; all pass → T10.
3. Asked to decide anything → fail closed (T11). A second time on this package → exception (`brawn-failed-closed-twice`).

## Done means

- Every done-means check passes, with evidence linked.

## Deviations from the standard job

- Reads nothing but the package and its inputs.
