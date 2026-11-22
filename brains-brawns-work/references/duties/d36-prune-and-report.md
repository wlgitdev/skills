# D36 Prune profiles and report miss rates
Role: PMO Analyst   Station: Line   Trigger: A stage closes
Inputs: the pack's profiles, `registers/quality.yaml`, `registers/competence.yaml` ([competence-register](../../assets/contracts/competence-register.schema.json))
Outputs: pruned profiles, holder miss rates

```yaml
needs:
  - capability: metrics
    usage: "compute miss rates and row use"
    quality: [accuracy]
```

Profiles grow from escapes; without pruning they bloat. Holders drift; miss rates show it.

## Steps

1. Per type, keep at most 9 learned rows: drop the one triggered longest ago (`last_triggered`) as a proposal for D34.
2. Report each holder's miss rate (findings and escapes it originated). A breach → its re-test trigger (D6).

## Done means

- Every type has ≤9 learned rows, or a proposal to cut one.
- Every holder has a miss rate, or "not recorded".

## Deviations from the standard job

- None
