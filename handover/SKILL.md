---
name: handover
description: >
  Reads the newest handover comment on a tracker issue at session start and
  writes a new one at session end, under six fixed headings, so the next
  session (person or agent) picks up where this one stopped. Use for any
  "handover", "what is the next step" or "end session" request. Not for
  ordinary status comments, which stay 1-3 plain sentences; handover
  comments are the one exception to that rule.
license: Apache-2.0
compatibility: >-
  Works in any agent that reads Agent Skills and can list and post comments
  on the project's issue tracker; no scripts.
metadata:
  author: wlgitdev
  version: "1.0.0"
---

# handover

## Start of session (the user gives an issue ID)
1. List the issue's comments, oldest first, with the tools for the project's tracker. If a stack skill that names the tracker is installed, use what it records; otherwise ask the user which tracker and tools to use.
2. Take the newest comment that contains all six headings: Goal, Done, In Progress, Blocked, Key Decisions, Next Steps.
3. Quote its Next Steps line word for word. Add nothing else until the user asks.
4. If no comment qualifies, say "No handover found" and ask the user for a seed. Never infer state from the issue description or memory.

## End of session (the user says "handover" or "end session")
1. Write one comment on the same issue.
2. Use exactly these headings, in this order, each on its own line: Goal, Done, In Progress, Blocked, Key Decisions, Next Steps.
3. Next Steps is one concrete action, not a list.
4. Stay under 6,000 characters. Count before posting; if over, shorten Done first.
5. Plain language. No secrets, tokens or file contents.
6. Tracker comments are normally 1-3 plain sentences: a status, a blocker or a question, never a progress diary. A handover comment is the one exception and may be longer. Every other tracker comment still follows the rule.
