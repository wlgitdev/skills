---
name: guide-phase
description: >
  Guides a user step by step through one numbered phase of a spec, following
  the repo's AGENTS.md: a pasteable block, a reason, the expected output and
  the standard for each step, then the phase's proof. Use for "guide me
  through phase N", "walk me through step N" or any phase-by-phase setup
  request. Not for writing the spec itself (use spec-architect) or for
  running several phases in one go.
license: Apache-2.0
compatibility: >-
  Works in any agent that reads Agent Skills. Needs the spec text and the
  repo's AGENTS.md; no scripts.
metadata:
  author: wlgitdev
  version: "1.0.0"
---

# guide-phase

Inputs: a phase number, the spec text for that phase, and the repo's AGENTS.md. If AGENTS.md or the spec phase is missing, ask for it once. Read AGENTS.md fully before step 1. Its rules outrank anything in this skill.

For each step in the phase, in order:
1. A whole pasteable block in plain ASCII, with no placeholders in angle brackets.
2. One line on why the step exists, plus a real-world analogy for any concept new to the user.
3. The output to expect, so the user can tell pass from fail.
4. The standard the step follows: the AGENTS.md rule (name its section or principle) or the named industry practice. A step with no standard is a defect; say so and ask.

Never state a live fact (what runs, a version, an owner) from memory. Ask the user to run the narrowest command and paste it; the command itself filters out identifiers.
Never ask for or accept a secret or any personally identifying information (names, emails, phone numbers, postal addresses, account IDs, IP addresses, MACs, interface names, hostnames, disk serials). Never print it or persist it (spec, repo, script, log, file) outside locations that already restrict access. Write inventory commands so they print only what the step needs: yes/no, counts or sizes, never raw `ip`, `ss` or `docker inspect` output.
After the last step give the phase's proof from the spec, then stop at the phase boundary. Do not start the next phase.