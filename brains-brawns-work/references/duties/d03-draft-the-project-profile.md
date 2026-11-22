# D3 Choose the pack and draft the project profile
Role: Project Manager   Station: Line   Trigger: A signed mandate
Inputs: [mandate](../../assets/contracts/mandate.schema.json), the packs in `assets/packs/`, or your own
Outputs: [project-profile](../../assets/contracts/project-profile.schema.json)

```yaml
needs:
  - capability: record-store
    usage: "write project-profile.yaml"
    quality: [traceability]
```

The profile says which pack expands the work, against which facts, at which pinned versions.

## Steps

1. Choose the pack whose product types fit the mandate's products: one bundled in `assets/packs/`, or your own anywhere, named by `pack.path`. None fits → exception (`decision`) proposing a new pack.
2. Name any authorities or standards the project uses instead of the pack's (`authorities`, `standards`).
3. Record facts the pack's profile rows test (`applies_when`), channels, stakeholders and data classes.
   The pack's `facts` list gives each fact as the plain question to put to the Sponsor at D4.
4. Pin core, pack, bars and bindings to their current released versions.

## Done means

- `project-profile.yaml` passes its contract, unsigned.
- Every fact any profile row tests has a value.

## Deviations from the standard job

- None
