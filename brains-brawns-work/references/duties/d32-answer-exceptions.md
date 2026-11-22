# D32 Answer exceptions
Role: Project Sponsor   Station: Line   Trigger: Unanswered exceptions; the stage's undecided findings
Inputs: [exception](../../assets/contracts/exception.schema.json)s
Outputs: [exception](../../assets/contracts/exception.schema.json)s (answered)

```yaml
needs:
  - capability: work-tracker
    usage: "the Sponsor's view"
    quality: [availability]
```

Every exception holds an item, so each answer frees work.

## Steps

1. Answer each: approved, refused or other, with detail.
2. Triage the batch of undecided findings: defect, backlog or drop.

## Done means

- Every exception in the view has an answer.

## Deviations from the standard job

- Answers in batches from one view.
