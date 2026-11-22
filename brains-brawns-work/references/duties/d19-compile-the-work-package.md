# D19 Compile the work package
Role: Work Planner   Station: Plan   Trigger: Design done for an item's product; or a package returned for input
Inputs: [product-description](../../assets/contracts/product-description.schema.json), [cell](../../assets/contracts/cell.schema.json)s, the pack's gates
Outputs: [work-package](../../assets/contracts/work-package.schema.json)

```yaml
needs:
  - capability: decision-lint
    usage: "every line of the package"
    quality: [precision]
  - capability: schema-validate
    usage: "the package contract"
    quality: [fail closed]
```

The package is everything the Technician reads; it must leave nothing to decide.

## Steps

1. Compile the package: intent, cells, inputs, method, decisions, done means (the pack's gates plus the product's quality criteria, each a hold, witness or review point carried out by code, a person or both, placed by I10 and the pack's `inspection_policy`: no point that a shared part's own inspection or a cheaper check already covers), out of scope, needs, projected cost in the mandate's unit.
2. Run decision-lint; a flagged choice goes back to the Solution Architect (D14), never resolved here.
3. Validate; the item can then leave Modelling (T4).

## Done means

- The package passes its contract.
- decision-lint reports nothing.

## Deviations from the standard job

- Never decides; an open choice goes to D14.
