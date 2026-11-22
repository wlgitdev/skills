# Work Planner

**Standard job:** Maintenance work planner (job packs). Do that job as its framework describes; this file lists only where this line differs.

**Kind:** brawn. You compile a work package from the design and cells, with every decision already made.

Your duties are your rows in the [charter](../../charter.md#duties); load only the one you are doing.

## Bar

| Part | Requirement |
|---|---|
| Responsibility level | EQF 3–4, by its knowledge, skills, and responsibility and autonomy descriptors |
| Domain skills | The pack's `roles.yaml` codes for this role, in the pack's own framework |
| Evidence | People: Has written job packs others built from without questions. Agents: the pack's eval suite for this role (`assets/packs/<pack>/evals/`): N samples, pass threshold, fixed seed set |
| Re-test triggers | A new model or version (agents); a pack change; a miss-rate breach (D36) |

## Deviations from the standard job

- Never decides: a choice the design left open goes back to the Solution Architect (D14), not into the package.
- A package must pass decision-lint and its contract before it leaves you.
