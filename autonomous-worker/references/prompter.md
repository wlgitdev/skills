# The prompter's part

Their time is the scarcest thing in the run. Batch it: one message at the start, as little as possible in the middle, one kit and the proofs at the end.

## Start message

Ask only what the spec and their messages don't already answer. Number the questions, and give each a recommended answer so "yes to all" works.

1. **Agreed?** Is this spec the one to run, as it stands?
2. **Models.** Which model, at what effort, is the brain, and which is the brawn?
3. **Approved outside actions.** An exact list, such as "push branches and open pull requests on repo X". Say "nothing else" under it. Merging, deleting, spending and messaging people are each their own line, or not approved.
4. **Sign-offs.** Which phases may the inspector sign instead of the accountable person? Never the last MVP phase, or the last package of a plain spec.
5. **Acceptance lines that can't be checked,** each with a checkable version.
6. **Forks you can foresee,** as an if/then table. Have the designer list them if the spec has none.
7. **Things only they can do:** accounts, keys, approvals, access, facts about real machines. Say when each is needed and roughly how long it takes. Keys go in their secret store, never in the chat or the record.
8. **Limits.** Worker and retry defaults are in the record. Change any?
9. **Where the run folder lives.** Not in a public repo unless they say so.

Put the answers in the record: `models`, `approved`, `inspector_may_sign`, `limits`, `runtime`. Copy approvals word for word. Put if/then answers that aren't in the spec in `RUN/answers.md`, and name that file in `runtime`.

A fresh chat can't see where an approval was given. So the resume message repeats the approved list, and the prompter sends it. If a resume reached you another way, and the spec doesn't hold the list either, show it and get one yes before the next outside action.

## The kit

For steps on machines or accounts you can't reach. It is work like any other: job sheet, tests, inspection, and a rehearsal on stand-ins with made-up data. It must be:

- **short:** as few commands as possible, each ready to paste, with what they should see;
- **safe to repeat:** a second run changes nothing that is already right;
- **resumable:** it carries on after a stop, and says where it is;
- **undoable:** one command or a short list puts things back, rehearsed too;
- **previewed:** it shows what will change before changing it;
- **reported:** one PASS or FAIL line per check, then a total. No secrets, names, addresses or private content, so it is safe to paste.

Tell them what the rehearsal could not cover. The kit tests those things first.

A FAIL comes back as a pasted report. Fix it and send a new version; the default is 3 rounds, then stop and rethink with the designer.

## Final report

Short and plain: what works and who proved it; choices made without them, and how to undo each; what wasn't tested; workers used; where everything is.
