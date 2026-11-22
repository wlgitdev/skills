# Reachability check (software; run before finalising phase order)

After drafting all phases but before committing to their order, build this table under its own `## Reachability check` heading:

| Affordance | Introduced in | Backing capability | Backing capability lands in |

- An **affordance** is anything a phase's UI or interface lets the user invoke: a button, chip, form field, endpoint call or toggle.
- A **backing capability** is the contract field, procedure or piece of state the affordance reads or writes.

**Rules for every row:**
- The backing capability lands in the same phase as the affordance, or earlier.
- An MVP affordance is backed by an MVP phase.

A row that breaks either rule is a defect in the spec, not the implementation. Resolve it in one of three ways before the spec is final:

1. **Move the affordance** to the phase where its dependency actually lands.
2. **Pull the dependency earlier.** Do this only if it is small and does not distort that earlier phase's own scope, and never from Refinement into MVP without a `why_mvp:` line.
3. **Stub or disable the affordance** in earlier phases with a stated reason ("disabled pending P6, see reachability check"), so the gap is a documented decision, not a silent one.

The table is part of the spec, so a later reread exposes the same reasoning a reviewer would otherwise have to reconstruct.
