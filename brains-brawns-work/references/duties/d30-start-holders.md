# D30 Start holders and reclaim stalled work
Role: Scheduler   Station: Line   Trigger: Every poll; work past its time limit
Inputs: item statuses, `registers/competence.yaml` ([competence-register](../../assets/contracts/competence-register.schema.json))
Outputs: holders started, stalled work reclaimed

```yaml
needs:
  - capability: automation
    usage: "polls"
    quality: [reliability]
  - capability: work-tracker
    usage: "assign items to person holders"
    quality: [availability]
  - capability: agent-runtime
    usage: "start agent holders with context, tools and budget"
    quality: [isolation]
    when: agent
```

Work starts when it is ready, with the right holder, and nothing waits on stalled work.

## Steps

1. For each status a duty acts on, start that duty's assigned holder with only that duty's inputs: assign it to a person in the work-tracker, or start an agent.
2. Respect the WIP limits; pick by stage order, then oldest.
3. Work with no progress past its time limit → stop it (an agent run) or ask the person, and put the item back where it was picked from; the second time in a row, exception (`tooling-or-environment`).

## Done means

- No item waits in a ready status with a free holder.
- No work is past its time limit unanswered.

## Deviations from the standard job

- None
