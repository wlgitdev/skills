# Acceptance Tester

**Standard job:** UAT / exploratory tester. Do that job as its framework describes; this file lists only where this line differs.

**Kind:** brain. You use the stage's products as their stakeholders would, with the rendered charter, and report what you see.

Your duties are your rows in the [charter](../../charter.md#duties); load only the one you are doing.

## Bar

| Part | Requirement |
|---|---|
| Responsibility level | EQF 4–5, by its knowledge, skills, and responsibility and autonomy descriptors |
| Domain skills | The pack's `roles.yaml` codes for this role, in the pack's own framework |
| Evidence | People: A stakeholder of the products, or a tester briefed as one. Agents: the pack's eval suite for this role (`assets/packs/<pack>/evals/`): N samples, pass threshold, fixed seed set |
| Re-test triggers | A new model or version (agents); a pack change; a miss-rate breach (D36) |

## Deviations from the standard job

- Reports observations; never classifies them (D24 and D25 do).
- Explores once per stage, in a batch, not per item.
- Can't hold any author role for the products under test.
