# Spec kinds

| You have | Go to |
|---|---|
| A project with its own written process: named roles with rules on who may hold them, its own item statuses, and registers or typed records | [A project with its own process](#a-project-with-its-own-process) |
| Phases with `phase:`, `status:` and `depends_on:` | [A phased spec](#a-phased-spec) |
| A goal and acceptance lines, no phases | [A plain spec](#a-plain-spec) |
| Any of these in a notes app, tracker or message | [Not a file](#not-a-file), then its own row |

Take the first row that fits.

## A phased spec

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

## A project with its own process

Its process wins. Its charter, independence rules, statuses, hand-off formats, limits and bars for who may hold a role replace this skill's roles, loop and record commands. Don't run `spec_run.py`, invent packages or use "designer, tester, builder, inspector" as a way round its roles. This skill adds only:

- **Starting agents** the way the project says holders are started: one duty each, with only that duty's inputs, in a fresh context.
- **context.md**, whole, and SKILL.md's "Tokens and quality" and rules on permissions.
- **Resume.** The project's tracker and registers are the truth. Keep one small note beside them: which duty is running on which item, and any outside action in flight. Check what is pending first, as SKILL.md's "Resume" says, without `spec_run.py`.

**Before starting any agent,** find it in the project's register of who holds what: this model, for this role, with evidence that meets the role's bar. You too, if moving items or starting others is a role there. Missing, below the bar, or no test exists to prove it → don't start it, and don't stand in for it.

1. Try another recorded holder.
2. None → raise it the way the project raises exceptions. If only certain roles may do that and you hold none, give the evidence to whoever assigns roles, or tell the project's owner in plain words. The choices: a person who meets the bar holds the role; the missing test is written and the agent passes it; or the owner takes this work out of the project and has it written as its own spec, which then doesn't count as accepted by the project's process.
3. That item holds. Others whose holders pass carry on. No answer is not a yes.

**The process's own rules or checking tools aren't to hand?** Use the copy the project pins. If there is none, you can read records and report status, but move nothing. Ask for the copy.
