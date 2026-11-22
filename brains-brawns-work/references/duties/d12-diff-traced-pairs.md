# D12 Diff traced pairs
Role: QC Inspector   Station: Plan   Trigger: Both PBSs written
Inputs: author and reviewer [product-breakdown](../../assets/contracts/product-breakdown.schema.json)
Outputs: [model-diff](../../assets/contracts/model-diff.schema.json)

```yaml
needs:
  - capability: record-store
    usage: "read both PBSs; write plans/<stage>/model-diff.json"
    quality: [integrity]
```

Two plans that cite the same need should agree; where they don't, someone missed something.

## Steps

1. Run `scripts/diff.py --author A --reviewer B`.
2. Gaps (needs one side covers and the other doesn't, differing pairs, uncited nodes) go to the Project Manager to resolve in the author PBS, each with the reviewer's node as evidence.
3. Re-run until the result is `resolved`.

## Done means

- The model diff's result is `resolved`.

## Deviations from the standard job

- Judges nothing: every difference goes back to the author to resolve or except.
