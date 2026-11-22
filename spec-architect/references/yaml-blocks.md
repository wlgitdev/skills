# YAML blocks: goal, phase, proof, handoff

## Contents
- Goal block
- Phase block
- Proof rules
- Handoff block
- YAML that parses

## Goal block

Use one per goal; this is the whole spec for small, single-sitting work.
- `requirements:` are things the finished result does or provides.
- `acceptance:` lines are given/when/then and must be checkable by observation, not by opinion.

```yaml
goal: Guest invitations
requirements:
  - collect: guest list with dietary needs and contact details
  - issue: invitation with date, venue, arrival time
  - track: RSVPs to a running headcount
acceptance:
  - given a confirmed venue and date, when invitations issue, then every guest on the list has been contacted by at least one channel
  - given a guest replies, when RSVP recorded, then headcount updates the same day
  - given no reply within 10 days, when chase deadline passes, then guest is followed up by phone
```

```yaml
goal: Authenticated access
requirements:
  - validate: email/password credentials
  - generate: signed session token
  - restrict: access to protected routes
acceptance:
  - given unauthenticated user, when valid credentials submitted, then access token issued
  - given invalid credentials, when login attempted, then 401 returned and attempt logged
```

## Phase block

```yaml
phase: P2
band: mvp            # mvp | refinement
moscow: must         # must | should | could
status: not-started  # not-started | in-progress | paused | done | benched
responsible: prompter      # whoever does the work: a person, AI, or a named role
component: Orders API
depends_on: [P1]
unblocks: [P3, P5]
why_mvp: ""          # MVP quality attributes only; otherwise omit
thickens: ""         # Refinement only: the phase it improves
requirements:
  - create: order from basket contents
  - read: order by id
acceptance:
  - given a valid basket, when POST /orders, then 201 and the new id returned
proof:
  start: "dotnet run --project src/Api    # listens on :5000"
  drive: "Postman: POST /orders, then GET /orders"
  observe: "POST returns 201 + id; GET returns the row just written"
  proves: "service reads and writes the real schema built in P1"
```

```yaml
phase: P1
band: mvp
moscow: must
status: not-started
responsible: prompter
component: Booked function room
depends_on: []
unblocks: [P2, P3, P4]
proof:
  start: "visit the venue at the booked start time"
  drive: "walk the room; count chairs; plug something into the sockets you intend to use"
  observe: "capacity matches headcount ceiling, power reaches the corner the band needs, doors unlocked at the hour stated on the booking"
  proves: "the space physically supports everything later phases assume"
```

## Proof rules

- **`proof` is the stage gate.** Work does not move on until the accountable person has seen the expected result. Automated checks are welcome alongside it, but do not replace it.
- **`start` is how the reader brings the component to life** (run it, open it, turn up). Where a component is simply present rather than started, write `start: "already in place; no action"` rather than dropping the field.
- **Prove things with ordinary tools the reader already has:** their usual SQL client, curl or Postman, a browser, SSH, a phone call, their own eyes and a tape measure. A bespoke rig built for the occasion is itself unverified, and it hides the faults it was meant to expose.
- **A Refinement phase's `proof` ends with** `regression: "re-run the MVP end-to-end proof from P<last MVP>"`, so thickening never silently breaks the skeleton.

## Handoff block

Every phase ends with a `#### P<n> handoff` heading holding this block. It lets whoever picks up the phase next start without rereading the whole spec: the reader after a break, an AI being guided through the phase, or another person. The person picking it up fills `situation` and `assessment` when they stop; the spec author fills the rest.

```yaml
handoff: P3
to: AI                        # a person, AI, or a named role
situation: "not started"      # what is true right now; where work stopped
background: "P1 venue booked and walked; P2 headcount at 42 with 6 vegetarian"  # what earlier phases proved, in facts
assessment: ""                # risks, open questions, anything that looked wrong
recommendation: "get two quotes against the P2 headcount; confirm one in writing"  # the very next step
inputs:                       # everything needed to do the phase and nothing more
  - this phase's heading and YAML
  - the repo's AGENTS.md, if the work happens in a repo
done_when: "the P3 proof has been observed by the accountable person"
```

- **Never put secrets or personally identifying information in a handoff.** Point to where they are kept instead.
- **When `situation` changes,** update the top `status`, `status_note` and `updated` too.

## YAML that parses

Quote any value that contains `: ` or starts with a special character (`"date: DD/MM/YYYY"`, not `date: DD/MM/YYYY`). One unquoted colon breaks the whole block for any tool or AI that reads it.
