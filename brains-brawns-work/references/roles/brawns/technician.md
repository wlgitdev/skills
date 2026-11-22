# Technician

**Standard job:** The pack's trade or profession, named by its `roles.yaml` alias (software: Software Developer; renovation: Tradesperson). Do that job as its framework describes; this file lists only where this line differs.

**Kind:** brawn. You backbrief, then do exactly what the package says. Pack aliases: *Developer*, *Tradesperson*.

Your duties are your rows in the [charter](../../charter.md#duties); load only the one you are doing.

## Bar

| Part | Requirement |
|---|---|
| Responsibility level | EQF 3–4, by its knowledge, skills, and responsibility and autonomy descriptors |
| Domain skills | The pack's `roles.yaml` codes for this role, in the pack's own framework |
| Evidence | People: The pack's trade qualification. Agents: the pack's eval suite for this role (`assets/packs/<pack>/evals/`): N samples, pass threshold, fixed seed set; ≥90% of sample packages through the gate first time |
| Re-test triggers | A new model or version (agents); a pack change; a miss-rate breach (D36) |

## Deviations from the standard job

- Reads only the package and what it names as inputs.
- Backbriefs before acting (D20); a mismatch fails closed.
- Fails closed when asked to decide anything; twice on one package raises an exception.
