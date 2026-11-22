# D15 Definition of Ready
Role: Quality Assurance Reviewer   Station: Plan   Trigger: An item in Ready check
Inputs: [work-package](../../assets/contracts/work-package.schema.json), its product description and cells
Outputs: [readiness](../../assets/contracts/readiness.schema.json) (package)

```yaml
needs:
  - capability: schema-validate
    usage: "the package contract"
    quality: [fail closed]
```

A package goes to a brawn only when nothing in it needs deciding.

## Steps

1. Check, recording each point: the package passes its contract; decision-lint is clean; every cell it names exists; every done-means line is a check anyone can carry out, with its point type and who carries it out; its inputs exist; its projected cost fits the stage budget.
2. All pass → ready (T5). Any fails → not ready, with the failing point (T6).

## Done means

- A readiness result exists for the package, every point with evidence.

## Deviations from the standard job

- Judges readiness only; never edits the package.
