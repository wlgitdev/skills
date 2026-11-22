# D2 Sign the mandate and tolerances
Role: Project Sponsor   Station: Line   Trigger: An unsigned mandate
Inputs: [mandate](../../assets/contracts/mandate.schema.json)
Outputs: [mandate](../../assets/contracts/mandate.schema.json) (signed)

```yaml
needs:
  - capability: record-store
    usage: "write the signature"
    quality: [integrity]
  - capability: notify
    usage: "tell the Project Manager it is signed"
    quality: [delivery-assurance]
```

Nothing on the line starts without the Sponsor's mandate and tolerances.

## Steps

1. Read the mandate; change objectives, scope or tolerances as you decide.
2. Sign it: `signed.by`, `signed.date`.

## Done means

- `mandate.yaml` is signed and passes its contract.

## Deviations from the standard job

- Sign or refuse; never send it back with open questions: write the decision into it.
