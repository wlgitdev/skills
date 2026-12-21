# skills

A set of Agent Skills for framing problems, planning work and reviewing it.
Each folder holds one skill: a `SKILL.md` plus its references, assets and scripts.
Each skill is a plain Agent Skills folder and works in any agent that supports the standard. The repo also carries a plugin marketplace manifest for agents that install skills that way.

## Skills

- `autonomous-worker`: runs an agreed spec to completion, with little input from the prompter.
- `brains-brawns-work`: runs a large project with a few planning roles and many cheap doing roles.
- `code-surgery-consultant`: a writing style for small, precise code edits.
- `debug-expert`: a writing style for defining and chasing an unclear failure.
- `design-expert`: frames a problem in two phases, the right problem then the right solution.
- `design-reviewer`: reviews a design from several lenses at once.
- `guide-phase`: guides the prompter through one numbered phase of a spec.
- `handover`: reads and writes the handover note at the end of a work session.
- `prior-art-sweep`: looks for existing tools and prior art before anything is built.
- `spec-architect`: writes specs that someone else can carry out alone.
- `thermo-nuclear-code-quality-review`: a very strict maintainability review.

## How the skills fit

Start with `design-expert` for any problem, bug, idea or goal.
It skips ahead when the problem is already clear.
For an unclear failure it calls `debug-expert`,
then `prior-art-sweep` to look for what already exists.
Then it hands the work over:

| Work | Goes to |
| --- | --- |
| Unclear failure | `debug-expert` |
| Might exist already | `prior-art-sweep` |
| Light work (one person and AI, about 2 days) | `spec-architect` |
| Fine-grained work (many parts, days or weeks) | `brains-brawns-work` |

The prompter is never asked to size work unaided. `design-expert` gives its own estimate and reason;
when there is no spec to estimate from, `spec-architect` states the size in the spec
and recommends `brains-brawns-work` if it comes out bigger.

Once a spec is agreed, `autonomous-worker` can run all of it with agents,
and `guide-phase` can walk the prompter through one phase by hand.
On a `brains-brawns-work` project that skill's rules win;
`autonomous-worker` only adds how agents are run and resumed.

If a skill `design-expert` wants is not installed, it says so and carries on.
The prompter can overrule any route: each reply starts with a line
`Route: <skill>. Reason: <why>.`
Every skill also works alone: you can call any one directly.

## Install

```
/plugin marketplace add wlgitdev/skills
/plugin install design-workflow@wl-marketplace
```

## Standard

Every skill follows the [Agent Skills specification](https://agentskills.io/specification).

## License

Apache-2.0. See `LICENSE`.
