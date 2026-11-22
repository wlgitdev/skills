# D9 Intake
Role: Business Analyst   Station: Plan   Trigger: A stage boundary; or a new request
Inputs: [mandate](../../assets/contracts/mandate.schema.json), stakeholder requests
Outputs: [need-register](../../assets/contracts/need-register.schema.json)

```yaml
needs:
  - capability: work-tracker
    usage: "one item per confirmed need; intake form"
    quality: [availability]
```

Needs are the oracle every product cites; getting them right is cheaper than any rework.

## Steps

1. Write each request as a need: what and why, never how; Kano class; stakeholder; source.
2. Play each back to its stakeholder in their words; record the date.
3. Can't be taken as stated (conflicting, unclear, outside the mandate) → red card. Unresolved with the stakeholder → exception (`red-card`).
4. Confirmed needs get an item (T1, T2).

## Done means

- Every need in the register is confirmed, red-carded or withdrawn.
- Every confirmed need has a play-back date.

## Deviations from the standard job

- Never designs: no need names a solution.
