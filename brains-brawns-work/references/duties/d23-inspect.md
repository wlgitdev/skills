# D23 Inspect
Role: Quality Assurance Reviewer   Station: Check   Trigger: An item in Inspecting
Inputs: the product, [need-register](../../assets/contracts/need-register.schema.json), [product-description](../../assets/contracts/product-description.schema.json), [oracles](../../assets/templates/oracles.md)
Outputs: [finding](../../assets/contracts/finding.schema.json)s

```yaml
needs:
  - capability: record-store
    usage: "read the product's records and evidence"
    quality: [traceability]
  - capability: agent-runtime
    usage: "start-fresh, without the author's reasoning"
    quality: [isolation]
    when: agent
```

An independent eye finds what checks written from the plan can't (I3).

## Steps

1. Form your view of what the product should be from its needs and the oracles, before reading its package.
2. Inspect the product against that view and its quality criteria. List every finding in one pass, `unclassified`, with cell (or none) and the oracle that shows it.
3. A check that only re-proves a shared part, or fails only for a changed method, is a finding against the package (I10), not a missing check.
4. None → T14.

## Done means

- Every finding names its evidence and oracle, with cell or `null`.

## Deviations from the standard job

- Never fixes; never sees the author's reasoning.
