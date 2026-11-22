# D27 Receive an in-use report
Role: Business Analyst   Station: Line   Trigger: A report from use, through the intake form
Inputs: the report
Outputs: [escape](../../assets/contracts/escape.schema.json) (draft), a need, if it is one

```yaml
needs:
  - capability: work-tracker
    usage: "intake form"
    quality: [availability]
```

Escapes are the truest measure of the line; each one is received the same way.

## Steps

1. Play the report back to its reporter in their words.
2. Record what they did, saw and expected; hand to D28.

## Done means

- The report is played back and recorded with reporter, date and evidence.

## Deviations from the standard job

- Never designs a fix.
