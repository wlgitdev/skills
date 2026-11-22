# D7 Write the baseline
Role: Solution Architect   Station: Plan   Trigger: A project with existing work and no `baseline.yaml`
Inputs: the existing work, [project-profile](../../assets/contracts/project-profile.schema.json)
Outputs: `baseline.yaml`: products and their cells

```yaml
needs:
  - capability: record-store
    usage: "read the existing work; write baseline.yaml"
    quality: [traceability]
```

You can't plan changes to something nobody has described.

## Steps

1. List existing products by the pack's product types, as a PBS.
2. Run `scripts/expand.py` on it; mark each cell `built` where you can show it working, `untraced` where it exists with no need behind it.
3. Record each convention the work already follows. A convention beats the profile default unless the Sponsor decides otherwise (exception `decision`).

## Done means

- Every existing product is in the baseline with its cells marked.
- Each recorded convention cites where it is seen.

## Deviations from the standard job

- None
