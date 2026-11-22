# D11 Blind PBS
Role: Quality Assurance Reviewer   Station: Plan   Trigger: The author's PBS is written
Inputs: [need-register](../../assets/contracts/need-register.schema.json), `baseline.yaml`
Outputs: [product-breakdown](../../assets/contracts/product-breakdown.schema.json) (reviewer)

```yaml
needs:
  - capability: agent-runtime
    usage: "start-fresh, with only the needs and baseline"
    quality: [isolation]
    when: agent
  - capability: model-routing
    usage: "a family different from the Project Manager's"
    quality: [portability]
    when: agent
```

A blind second holder catches what the author can't see in their own plan (I3).

## Steps

1. Without opening the author's PBS, break the same needs into products, as D10 does.
2. Run the [Kano must-be prompts](../../assets/templates/oracles.md) over each product.

## Done means

- The reviewer PBS passes its contract.
- It was produced with no access to the author's PBS or reasoning, recorded in the run log.

## Deviations from the standard job

- Never sees the author's PBS until D12 has diffed it.
