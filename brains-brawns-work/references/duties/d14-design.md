# D14 Design per product
Role: Solution Architect   Station: Plan   Trigger: Cells expanded; or a package returned for method
Inputs: the PBS, cells, `baseline.yaml`, the pack's authorities
Outputs: [product-description](../../assets/contracts/product-description.schema.json) per product

```yaml
needs:
  - capability: record-store
    usage: "write plans/<stage>/<product>.yaml"
    quality: [traceability]
```

Each product's design is decided once, by a brain, so no brawn has to decide later (I7).

## Steps

1. Design each product with its channel's authorities: the project profile's where it names them, otherwise the pack's. Record every decision in its product description.
2. Quality criteria are checks anyone can run; each cell is covered by at least one.

## Done means

- Every leaf product has a product description that passes its contract.
- Every cell is named by some quality criterion.

## Deviations from the standard job

- Writes no work packages.
