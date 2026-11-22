# D4 Sign the project profile
Role: Project Sponsor   Station: Line   Trigger: An unsigned project profile
Inputs: [project-profile](../../assets/contracts/project-profile.schema.json)
Outputs: [project-profile](../../assets/contracts/project-profile.schema.json) (signed)

```yaml
needs:
  - capability: record-store
    usage: "write the signature"
    quality: [integrity]
```

Facts decide which cells exist, so the Sponsor owns them.

## Steps

1. Check the facts and channels against the mandate's scope.
2. Sign it.
3. Asking a person to sign: list every fact the pack asks, by its plain question, each with the proposed answer or "not answered yet" ([talking-to-people.md](../talking-to-people.md)).

## Done means

- `project-profile.yaml` is signed and passes its contract.

## Deviations from the standard job

- None
