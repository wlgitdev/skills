# Phasing: skeleton first, then thicken

## Contents
- Document rules
- Bands
- Components and order inside a band
- Dependencies and benching
- Worked examples

## Document rules

- **Top properties.**
  - `status` uses only `not-started · in-progress · paused · done · benched`.
  - `status_note` is required whenever status is `paused` or `benched`: one line saying where the work stopped and why (e.g. "paused mid P3: waiting on venue to confirm socket positions").
  - `updated` is the date the status last changed.
  - `accountable` is the one person who signs off every proof (RACI: exactly one).
- **Phase headings carry the band and priority,** so the folded outline alone answers "is this core or polish?": `### P<n> · <band> · <MoSCoW> · <name>`.
- **Phase numbers run continuously across bands** (P1–P3 MVP, P4 onwards Refinement), so "phase 4" means one thing.
- **Parked holds every "won't have this time" item,** so nothing silently disappears.

## Bands

| Band | MoSCoW | Holds | Ends with |
|---|---|---|---|
| MVP: walking skeleton | Must | The functional requirements without which the result does not work at all, each component in its thinnest real form | The first end-to-end run |
| Refinement: thickening | Should, Could | Everything that makes it better: quality attributes (security hardening, performance, backups, monitoring, accessibility, polish) and nice-to-have features | Each phase's own proof, plus a re-run of the MVP end-to-end proof |
| Parked | Won't (this time) | Ideas kept but not committed | Nothing |

- **The MVP holds functional requirements only.** A quality attribute enters only when the skeleton cannot run at all without it (e.g. a server that refuses unencrypted connections needs a certificate to start). The phase states this in `why_mvp:`. If you cannot write that line, the phase belongs in Refinement.
- **The skeleton is real, not throwaway.** Each MVP component is built and proven as it will stay; it is just thin. Refinement thickens what exists rather than replacing it.
- **Every Refinement phase names what it thickens** (`thickens: P2`).
- **No MVP phase may depend on a Refinement phase.** This is what makes the end visible: once the MVP band is done, something works, and everything after can be done in any order or benched.

## Components and order inside a band

A **component** is something that can exist on its own and be checked on its own. Test: can a person inspect or exercise it while everything else is still unbuilt?
- **Components:** a database, a running service, a provisioned host, a booked venue, a signed contract, a printed run of invitations.
- **Not components:** a "layer", a "module", a "workstream", "the catering side of things". Those are activities, and grouping by activity is how phases end up with nothing to look at.

Group each phase by a component and the observable deliverable it produces, never by an end-to-end slice of the eventual experience. **Every phase ends with something the reader can go and check with their own senses, that day.** If they cannot handle it, drive it, or walk into it and see the result, the phase boundary is in the wrong place.

- **Order:** bottom-up along the dependency chain within each band. What nothing else depends on comes first, then what depends only on that, outward to the thing the end user finally touches.
- **One component per phase.** Everything beneath it is real and already proven by hand, and nothing above it exists yet, so any failure belongs to the component just built.
- **Never slice a phase to deliver a taste of the final experience early.** "P1: a guest can arrive, eat and dance" or "P1: user says hello and sees it recorded" ships several half-finished, unverified components at once, and when it goes wrong nobody knows which one to blame.
- **The last MVP phase is the first point at which an end-to-end run is expected to succeed.**

## Dependencies and benching

Every phase lists `depends_on:` (phases that must be done first) and `unblocks:` (phases that list this one in their `depends_on`). The two mirror each other exactly.

- **A phase is safe to bench** when nothing still planned lists it in `depends_on`. Benching sets its status to `benched`; it stays in the document.
- **Benching a phase means benching everything in its `unblocks:` too.** The phase map shows that chain, so the reader sees what else goes before benching.

## Worked examples

**Hello-world app that records when it was said.** Everything is a Must, so there is no Refinement band.

| Phase | Component | Proof |
|---|---|---|
| P1 · MVP · Must | Database | Start the DB, connect with your usual SQL client, insert/select/update/delete by hand. Proves schema, keys and defaults before anything depends on them. |
| P2 · MVP · Must | API | Start it locally, drive CRUD through Postman against the P1 DB. Proves endpoints and mapping to real rows. |
| P3 · MVP · Must | Frontend | Launch it, click through. First end-to-end pass. |

**Setting up a server for a web app:**

| Phase | Component | Depends on | Proof |
|---|---|---|---|
| P1 · MVP · Must | Provisioned host | none | SSH in, confirm OS version, disk, memory. Proves the box exists and you can reach it. |
| P2 · MVP · Must | Runtime + firewall | P1 | Run `--version`, curl a hello endpoint from your laptop. Proves the app can run and the port is genuinely open from outside. |
| P3 · MVP · Must | Deployed application | P2 | Hit the public URL, exercise a real feature. End of the skeleton: it works. |
| P4 · Refinement · Should | Backups | P3 | Restore one backup into a scratch location, then re-run the P3 proof. Proves recovery works, not just that a backup job runs. |
| P5 · Refinement · Should | Monitoring | P3 | Trigger one alert on purpose and watch it arrive, then re-run the P3 proof. Safe to bench: nothing depends on it. |

**Fortieth birthday party:**

| Phase | Component | Proof |
|---|---|---|
| P1 · MVP · Must | Date and venue | Booking confirmation in hand; site visit walking the room. Nothing else can be sized until this is fixed. |
| P2 · MVP · Must | Guest list and invitations | Invitations issued; RSVPs arriving into a headcount you can read off. Proves reach before you commit money to numbers. |
| P3 · MVP · Must | Catering and drinks | Confirmed order against the P2 headcount. The night could now happen: people, place, food. |
| P4 · Refinement · Should | Entertainment and running order | Sound check in the P1 room, at the real socket, at the real volume. |
| P5 · Refinement · Could | Decorations and photo booth | Set up in the room on the day; nothing depends on it, so it is the first thing to bench. |

P4 shows why phases stay horizontal: sound-checking in the actual room proves the venue supports the band. Booking a band with no idea whether the venue has power in the right corner is a vertical bet on the final night.
