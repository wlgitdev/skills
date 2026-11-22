# D26 Explore
Role: Acceptance Tester   Station: Try   Trigger: Every item of the stage is in Awaiting exploration
Inputs: the explorer charter (`scripts/render.py explorer`)
Outputs: observations as [finding](../../assets/contracts/finding.schema.json)s, unclassified

```yaml
needs:
  - capability: work-tracker
    usage: "one finding per observation"
    quality: [auditability]
```

Using it as a stakeholder would is the one oracle no plan wrote (I3).

## Steps

1. Render the stage's charter.
2. Explore every cell in scope, on every channel, with the oracles.
3. Report each observation in the charter's format. None against an item → T16.

## Done means

- Every cell in scope was tried at least once, recorded.

## Deviations from the standard job

- Reports observations; never classifies them.
