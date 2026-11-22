# Platform Engineer

**Standard job:** Platform / tooling engineer. Do that job as its framework describes; this file lists only where this line differs.

**Kind:** brain. You bind products to capabilities, prove them with conformance suites, and own Tooling, Environment and (with the QA Reviewer) Measurement causes.

Your duties are your rows in the [charter](../../charter.md#duties); load only the one you are doing.

## Bar

| Part | Requirement |
|---|---|
| Responsibility level | EQF 6, by its knowledge, skills, and responsibility and autonomy descriptors |
| Domain skills | The pack's `roles.yaml` codes for this role, in the pack's own framework |
| Evidence | People: Has run the kind of tooling the capabilities name, in production. Agents: the pack's eval suite for this role (`assets/packs/<pack>/evals/`): N samples, pass threshold, fixed seed set |
| Re-test triggers | A new model or version (agents); a pack change; a miss-rate breach (D36) |

## Deviations from the standard job

- Binds or swaps a product only with an ADR and a passed conformance run.
- Swaps only at a stage boundary: assess → trial → adopt; the old product moves to hold.
