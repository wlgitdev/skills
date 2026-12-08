# Spec kinds

| You have | Go to |
|---|---|
| `mandate.yaml` and `project-profile.yaml`, or items with statuses such as Backbriefing and Gating | [A brains-brawns-work project](#a-brains-brawns-work-project) |
| Phases with `phase:`, `status:` and `depends_on:` | [A spec-architect spec](#a-spec-architect-spec) |
| A goal and acceptance lines, no phases | [A plain spec](#a-plain-spec) |
| Any of these in a notes app, tracker or message | [Not a file](#not-a-file), then its own row |

Neither of those skills needs to be installed.

## A spec-architect spec

Run it as it is. Phases are the packages.

| Its field | Use |
|---|---|
| `status` | `not-started`, `in-progress`, `paused`, `done`, `benched`; no other word. Benched phases are out of scope |
| `depends_on` | Every phase named must be `done` first |
| `responsible` | Who does the work: AI or a role → workers; a person → their step; both → split it, the agents' part first |
| `requirements`, `acceptance` | What the tester tests and the inspector judges |
| `proof` | A gate. The accountable person signs it, unless they handed that phase's sign-off to the inspector in so many words. The last MVP phase's proof is always theirs |
| `regression` | Part of the proof. An inspector who can't rerun it can't sign |
| `handoff` | The worker's starting facts: `background`, `assessment`, `recommendation`, `inputs` |

`spec_run.py` writes back only the phase's `status`, its handoff's `situation`, and the top `status`, `status_note` and `updated`. By hand, change those and nothing else, keep each on one line, and quote text. The spec's own checker still passes afterwards.

- **Design phase in the spec already?** Use it. Don't design twice.
- **Phase waits for time to pass** (a two-week trial)? Pause it, with the date in the note.
- **Anyone else changes the spec's text?** `next` refuses. Ask the prompter, then `agree`; the tester rechecks the locked tests. A change never adds an approval by itself.

## A plain spec

Leave the spec untouched. Have the designer write `RUN/packages.md`, and run `spec_run.py init` on that file. One block per package; a one-sitting spec is one package:

````markdown
### P1 · <thing that can be checked on its own>

```yaml
phase: P1
status: not-started
responsible: AI
depends_on: []
source: "<spec path and heading or lines>"
acceptance:
  - <copied from the spec word for word>
```
````

Every acceptance line in the spec lands in exactly one package. Make the last package the end-to-end check: the accountable person signs that one. The tester and inspector still read the spec itself.

Acceptance lines that can't be checked ("fast", "nice"): list them at the start, each with a checkable version to say yes to. Don't build against your own guess.

## Not a file

Save the text as `RUN/spec.md` and work from that. The app's page stays the prompter's. After each package, copy the changed status lines back if you can write there and that is approved; otherwise put them in your next message. At each resume, compare the page with your copy if you can reach it. A difference you didn't make is the prompter's: copy it over and run `agree`. If you can't tell who made it, ask.

## A brains-brawns-work project

The line wins. Its charter, independence rules, statuses, typed hand-offs, limits and holder bars replace this skill's roles, loop and record commands. Don't run `spec_run.py`, invent packages or use "designer, tester, builder, inspector" as a way round its roles. This skill adds only:

- **Starting agents** the way the Scheduler's duty (D30) says: one duty each, with only that duty's inputs, in a fresh context.
- **context.md**, whole, and SKILL.md's "Tokens and quality" and rules on permissions.
- **Resume.** The tracker and registers are the truth. Keep one small note beside them: which duty is running on which item, and any outside action in flight. Check what is pending first, as SKILL.md's "Resume" says, without `spec_run.py`.

**Before starting any agent,** find it in `registers/competence.yaml`: this model, for this role, with an `eval` entry that meets the role's bar. You too: moving items and starting holders are roles with holders. Missing, below the bar, or no samples in the pack's suite → don't start it, and don't stand in for it.

1. Try another recorded holder.
2. None → the Process Owner raises the line's `holder-below-bar` exception to the Sponsor. If you hold no role you can't raise it: give the Process Owner the evidence, or tell the Sponsor in plain words. The choices: a person who meets the bar holds the role; or the suite gets its samples and the agent is tested (D6); or the Sponsor takes this work off the line and has it written as its own spec, which is then not line-accepted.
3. That item holds. Others whose holders pass carry on. No answer is not a yes.

**The skill isn't installed?** Use the project's own pinned copy of the line. If there is none, you can read records and report status, but move nothing: its hand-offs are checked by its own code. Ask for the copy.
