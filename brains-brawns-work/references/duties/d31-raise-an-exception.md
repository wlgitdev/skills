# D31 Raise an exception
Role: Any role   Station: Line   Trigger: Any exception trigger in the charter
Inputs: the evidence
Outputs: [exception](../../assets/contracts/exception.schema.json)

```yaml
needs:
  - capability: notify
    usage: "deliver to the Sponsor"
    quality: [delivery-assurance]
```

The Sponsor hears about the line only through exceptions, so each one is complete.

## Steps

1. Fill the [exception template](../../assets/templates/exception.md) and its contract.
2. Set the item's exception flag; it holds in place.
3. Send it through the Sponsor's channel in the competence register. A Sponsor who reads `plain` gets it written by [talking-to-people.md](../talking-to-people.md); the record keeps the template's fields.

## Done means

- The exception passes its contract and was delivered.

## Deviations from the standard job

- None
