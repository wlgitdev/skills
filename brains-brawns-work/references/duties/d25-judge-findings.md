# D25 Judge findings with no cell
Role: Quality Assurance Reviewer   Station: Check   Trigger: A finding with no cell
Inputs: [finding](../../assets/contracts/finding.schema.json), [oracles](../../assets/templates/oracles.md), the profiles
Outputs: [finding](../../assets/contracts/finding.schema.json) (judged), candidate profile rows

```yaml
needs:
  - capability: record-store
    usage: "write the judgement"
    quality: [traceability]
  - capability: agent-runtime
    usage: "fresh"
    quality: [isolation]
    when: agent
```

A finding with no cell is either a hole in the profiles or new scope; a brain must say which.

## Steps

1. Must-be (a Kano prompt answers "no") or inconsistent with the product (a HICCUPPS letter) → defect, origin Plan, Missing, plus a candidate profile row.
2. Genuinely new scope → backlog: a new need for D9.
3. Can't decide → exception (`decision`) for the Sponsor's batch.

## Done means

- Every finding has a judgement with basis and reason.

## Deviations from the standard job

- None
