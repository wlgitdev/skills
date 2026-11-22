# D29 Move items and keep registers
Role: Configuration Librarian   Station: Line   Trigger: Every poll
Inputs: item statuses, duty outputs, the charter's Transitions
Outputs: status moves, registers, `baseline.yaml` per accepted stage

```yaml
needs:
  - capability: automation
    usage: "level-triggered polls, idempotent moves"
    quality: [reliability]
  - capability: work-tracker
    usage: "statuses and fields"
    quality: [auditability]
```

One mover, on evidence, keeps every item's status true.

## Steps

1. For each item, find the Transitions row whose evidence exists; make that move. A returned item re-enters at the charter's re-entry status.
2. A status or move the charter doesn't explain → exception (`unexplained-status`).
3. Append findings to `registers/quality.yaml`, exceptions to `issues.yaml`.
4. After a go at D18, mark the stage's cells `built` in `baseline.yaml`.

## Done means

- A repeat poll changes nothing.
- Every move cites its evidence.

## Deviations from the standard job

- Moves only along the charter's Transitions.
