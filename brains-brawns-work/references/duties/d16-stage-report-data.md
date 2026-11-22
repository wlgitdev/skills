# D16 Stage report data
Role: PMO Analyst   Station: Line   Trigger: Every item of the stage is in Awaiting stage acceptance, Returned or Withdrawn; or a tolerance breach
Inputs: `registers/quality.yaml`, item history, cells, cost records
Outputs: [stage-report](../../assets/contracts/stage-report.schema.json) (metrics)

```yaml
needs:
  - capability: metrics
    usage: "compute the stage's metrics"
    quality: [accuracy]
```

The Sponsor decides on numbers, not impressions.

## Steps

1. Run `scripts/meter.py` on the stage's registers and cells.
2. Fill tolerance used for all six areas from the cost records, stage dates, registers and the risk log.

## Done means

- The stage report's metrics and tolerance used are filled from the record, or say "not recorded".

## Deviations from the standard job

- None
