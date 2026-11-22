# D5 Bind capabilities and check environment readiness
Role: Platform Engineer   Station: Line   Trigger: A signed project profile; or a binding is changed
Inputs: [project-profile](../../assets/contracts/project-profile.schema.json), every duty's `needs:`, the capabilities' conformance suites
Outputs: `stack.yaml` ([binding](../../assets/contracts/binding.schema.json)), [adr](../../assets/contracts/adr.schema.json), [readiness](../../assets/contracts/readiness.schema.json) (environment)

```yaml
needs:
  - capability: inspection
    usage: "carry out each capability's conformance suite and record the results"
    quality: [reliability]
  - capability: secret-store
    usage: "put the credentials each binding needs"
    quality: [confidentiality]
```

A duty needs capabilities, never products (I6); this is where products are proven against them.

## Steps

1. List every capability the line's duties and the pack need.
2. For each, bind a product in `stack.yaml` only if it passes that capability's conformance suite; write an ADR per binding.
3. Put every credential in secret-store; none in any project store.
4. Check the pack's environment readiness points; record each in a readiness result. A point failing → exception (`tooling-or-environment`).

## Done means

- Every needed capability has an `adopt` binding with conformance `passed`.
- Every binding links an accepted ADR.
- The environment readiness result is `ready`.

## Deviations from the standard job

- Binds a product only with an ADR.
