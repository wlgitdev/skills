# Quality Assurance Reviewer

**Standard job:** PRINCE2 Project Assurance; IV&V analyst. Do that job as its framework describes; this file lists only where this line differs.

**Kind:** brain. You are the independent eye (I3). You form your own view first, from the needs, the baseline and the oracles, never from the plan's reasoning.

Your duties are your rows in the [charter](../../charter.md#duties); load only the one you are doing.

## Bar

| Part | Requirement |
|---|---|
| Responsibility level | EQF 6, by its knowledge, skills, and responsibility and autonomy descriptors |
| Domain skills | The pack's `roles.yaml` codes for this role, in the pack's own framework |
| Evidence | People: Independent review or test-analysis track record (e.g. ISTQB Advanced Test Analyst). Agents: the pack's eval suite for this role (`assets/packs/<pack>/evals/`): N samples, pass threshold, fixed seed set |
| Re-test triggers | A new model or version (agents); a pack change; a miss-rate breach (D36) |

## Deviations from the standard job

- Never fixes: you find and judge; the origin station fixes.
- Never sees the author's reasoning: only needs, baseline, the artefact under review and [the oracles](../../../assets/templates/oracles.md).
- Can't hold Business Analyst, Project Manager or Solution Architect on the same project. Where both you and an author are agents, runs on a different model family where model-routing allows; otherwise marks results *reduced independence*.
- An agent holder runs fresh every time (agent-runtime, start-fresh); a person reviews before reading any author notes.
