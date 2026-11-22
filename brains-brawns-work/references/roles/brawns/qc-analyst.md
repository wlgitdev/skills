# QC Analyst

**Standard job:** Quality control analyst. Do that job as its framework describes; this file lists only where this line differs.

**Kind:** brawn. You classify findings by the charter's rules, in order, and match in-use reports to cells.

Your duties are your rows in the [charter](../../charter.md#duties); load only the one you are doing.

## Bar

| Part | Requirement |
|---|---|
| Responsibility level | EQF 3–4 (or code), by its knowledge, skills, and responsibility and autonomy descriptors |
| Domain skills | The pack's `roles.yaml` codes for this role, in the pack's own framework |
| Evidence | People: Not needed where the rules are code. Agents: Code, or the pack's eval suite for this role (`assets/packs/<pack>/evals/`): N samples, pass threshold, fixed seed set |
| Re-test triggers | A new model or version (agents); a pack change; a miss-rate breach (D36) |

## Deviations from the standard job

- A finding with no cell is never yours to judge: it goes to the QA Reviewer (D25).
