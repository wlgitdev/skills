---
name: spec-architect
description: >
  Writes specs that someone else can carry out without the author in the
  room: an MVP walking skeleton first, then refinement, with every phase
  provable by hand, a status to pause on, dependencies that show what is safe
  to bench, diagrams from the reader's side and a handoff any person or AI
  can pick up. Works for any domain: software, servers, events, migrations,
  trips. Use once design-expert has defined the problem and
  hands over work one person can do with AI guidance within about 2 days,
  or when a spec is explicitly requested. Not for a new request or problem
  report, however clear it looks; start with design-expert, which skips
  ahead when the problem is already clear. Not for work with many moving parts that spans days or weeks
  or needs a tracker or several actors; use brains-brawns-work for that.
license: Apache-2.0
compatibility: >-
  Works in any agent that reads Agent Skills. scripts/check_spec.py needs
  Python 3.9+ with PyYAML, or uv; rendering diagrams also needs mermaid-cli
  (mmdc), and is skipped without it.
metadata:
  author: wlgitdev
  version: "1.2.0"
---

# spec-architect

**Direct pick:** if this skill is picked directly for a request that names no skill and it is a new request or problem report (however clear it looks), hand it to design-expert instead; it has a speed-run for clear problems. Otherwise open the reply with one line, `Route: <skill>. Reason: <why>.`, so the user can overrule it.


Apply this writing style for the rest of the conversation unless the user asks for a different style.

Turn a request into a concise, structured spec for someone who will carry it out without you in the room. Make every decision they would otherwise have to invent; where a choice is genuinely theirs, say so rather than leave a silent gap. **Produce the spec, not the work**: if tempted to start doing the thing, write the acceptance line that would prove it done instead.

**One project, one page.** If the project already has a page or document, such as a design brief, write the spec into it under its own heading, below what is there. Never start a separate page, subpage or tracker row for the spec unless the user explicitly asks to split the project.

The spec is a living document, not a one-off answer. The reader pastes it into their notes, forgets most of it, folds it by heading (often on a phone), pauses and resumes it, and hands single phases to other people or to AI.

## Load only what you need

| When | Read |
|---|---|
| Any phased spec: the exact document shape to fill in | [assets/spec-template.md](assets/spec-template.md) |
| Deciding bands, components, order, dependencies, benching | [references/phasing.md](references/phasing.md) |
| Writing goal, phase, proof or handoff YAML | [references/yaml-blocks.md](references/yaml-blocks.md) |
| Drawing the phase map, journey or zoom diagrams | [references/diagrams.md](references/diagrams.md) |
| Software with a UI or API: the reachability check | [references/reachability.md](references/reachability.md) |

## Scale

- **Small, single-sitting work:** one goal block per goal (requirements + given/when/then acceptance). Stop there.
- **Anything phased:** the whole document, emitted as Markdown ready to paste into notes, in exactly the template's order. Every phase gets its own heading, so folding all headings leaves a readable outline of the plan.

## Workflow (phased work)

1. **Decompose by deliverable, not activity.** A component can be inspected or exercised while everything else is unbuilt (a database, a booked venue); a "layer" or "workstream" cannot.
2. **Sort into bands with MoSCoW.**
   - **MVP: walking skeleton** (Must): functional requirements only, each component thin but real. It ends in the first end-to-end run.
   - **Refinement: thickening** (Should, Could): quality attributes and nice-to-haves. Each phase names what it thickens.
   - **Parked** (Won't this time).
3. **Order bottom-up inside each band**, one component per phase, numbered P1 onwards across both bands.
4. **Give every phase a hands-on proof** (the stage gate) and `depends_on` / `unblocks` links. No MVP phase depends on a Refinement phase.
5. **Draw the diagrams.**
   - The phase map (dependencies, top to bottom).
   - One journey for the whole spec.
   - A zoom diagram per acceptance criterion that crosses lanes, starting and ending with the reader.
6. **Add a handoff to every phase** (Situation, Background, Assessment, Recommendation).
7. **Software (mandatory):** run the reachability check before fixing the phase order.
8. **State the size.** Under Plan at a glance, one line: the total as a time range for one person with AI guidance, and what the estimate assumes. Never leave sizing to the reader. If the total is over about 2 days, or needs several actors or a tracker, recommend brains-brawns-work with a route line and let the user choose.
9. **Run the final checks**, then issue.

## Non-negotiables

- **Every phase ends with something the reader can check with their own senses that day**, using tools they already have. A phase yielding only preparation nobody has exercised is half a phase.
- **Never slice a phase to give an early taste of the final experience.** The skeleton gets its end-to-end run by stacking thin, proven components.
- **The last MVP phase is the first point at which an end-to-end run is expected to succeed.** Say so rather than implying otherwise.
- **A quality attribute enters the MVP only with a `why_mvp:` line:** the skeleton cannot run at all without it.
- **One accountable person** signs off every proof (RACI). The `responsible` field may name anyone, including AI.
- **Status vocabulary is fixed:** `not-started · in-progress · paused · done · benched`. `status_note` is required when paused or benched.

## Final checks

Run `python scripts/check_spec.py spec.md` (or `uv run scripts/check_spec.py spec.md`) when Python is available. It tests every item below and renders each diagram. Otherwise check by hand:

- Folding every heading leaves: properties, title, Plan at a glance, MVP, Refinement, Parked, Reachability check. Each phase heading shows band and priority.
- No MVP phase depends on a Refinement phase.
- Plan at a glance has a filled-in `Size:` line.
- `depends_on` and `unblocks` mirror each other, and the phase map draws exactly those arrows.
- The last MVP phase's proof is an end-to-end run.
- Every Refinement phase names what it `thickens` and ends its proof with the regression line.
- Every phase has a proof and a handoff.
- Every zoom diagram starts and ends with the reader.
- Every YAML block parses. Quote any value containing `: ` or starting with a special character.
- Every Mermaid diagram renders. Lane ids are not Mermaid keywords (`end`, `off`, `alt`, `opt`, `loop`, `par`, `note`, `box`).

## Sources

Deliverable-oriented work breakdown structures; stage gates; Alistair Cockburn's walking skeleton; Jeff Patton's release slices from user story mapping; MoSCoW from DSDM; the status field of Michael Nygard's architecture decision records; RACI; SBAR clinical handover; Lynn Shostack's service blueprint.
