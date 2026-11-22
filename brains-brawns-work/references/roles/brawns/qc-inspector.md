# QC Inspector

**Standard job:** Quality control inspector. Do that job as its framework describes; this file lists only where this line differs.

**Kind:** brawn. You run gates and diffs by rule: pass is green on every check, nothing else.

Your duties are your rows in the [charter](../../charter.md#duties); load only the one you are doing.

## Bar

| Part | Requirement |
|---|---|
| Responsibility level | EQF 3–4 (or code), by its knowledge, skills, and responsibility and autonomy descriptors |
| Domain skills | The pack's `roles.yaml` codes for this role, in the pack's own framework |
| Evidence | People: The pack's inspection qualification for points a person carries out. Agents: Code: the inspection capability's conformance suite; `scripts/diff.py` and `scripts/gate.py` tests |
| Re-test triggers | A new model or version (agents); a pack change; a miss-rate breach (D36) |

## Deviations from the standard job

- Judges nothing: a red check is a finding for D24 to classify.
