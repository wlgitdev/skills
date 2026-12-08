# Context: runtime, hand-over, sizes

The numbers here are defaults, not findings. The prompter or the spec may set others; note them under `runtime` in the record.

## What does this runtime offer?

Check your own tools and instructions; don't test by spending tokens. Save the answers as one line in the record's `runtime`, for example `sub-agents yes; meter no; compacts silently; wake-up no; effort setting yes`.

| Is there | Yes | No |
|---|---|---|
| A place that outlives the chat | Keep the run folder there | Say so before starting. Give the record to the prompter as a file or text after every package |
| Sub-agents | One per role, each with a fresh context | One role per fresh chat: give the prompter the brief to paste and the files it must read. Last resort, and only if the prompter agrees: play the roles in turn in this chat, tester before designer, rereading only that role's inputs. Write `reduced independence` in every inspection and in the report. Such an inspection signs nothing off unless the prompter accepts that too. Hand over after every package |
| A choice of models | The approved brain and brawn | One model for all roles. Say so at the start |
| An effort setting | What the prompter approved; otherwise the runtime's default | Nothing to do |
| A context meter | Use the hand-over rule | Use the countable signs below |
| Automatic compaction | It may happen silently at any moment. The record covers you | The chat may stop dead at its limit. Hand over early |
| Compaction on request | Use it at a package boundary, with the resume message as what to keep | Start a fresh chat |
| Wake-ups or background runs | Keep one wake-up queued while waiting on something slow; cancel it at the end | Check slow things when the prompter comes back; say when that is worth doing |
| Parallel workers in separate copies | Only for READY packages that touch different files | One at a time. This is also the default: side by side is faster, not cheaper |

## Hand-over rule

Decide at a package boundary, after the save and before the next package. Never mid-package.

- **With a meter:** hand over once half the room before the limit is used, or when what is left is under twice what the dearest package so far took. The limit is where compaction or the hard stop happens.
- **Without one:** hand over after 3 packages in this context, or once you have read and written about 100,000 characters. One long log can be that much.
- **How, best first:**
  1. Compact on request.
  2. Start a fresh chat yourself, with the resume message.
  3. If the runtime compacts by itself, carry on.
  4. Stop, and give the prompter the resume message.

One coordinator at a time: after handing over to another chat, do nothing more, and cancel your wake-ups.

## Does a package fit?

Before building, add up what the worker must read (file sizes) and what it will write. Over a third of its fresh context → split first; tool output and retries fill the rest. At about 4 characters to a token of English, a third of a 100,000-token context is about 130,000 characters. Code and other languages take more tokens.

A worker that replies TOO BIG has saved what it finished. Have the designer split what is left.

## What to save, and when

- **Before** starting a worker or an outside action: the `worker` or `--starting` command. A cut-off then leaves a trace.
- **After** every step: `--finished`, with `--where`.
- **After** every package: the work itself, committed or stored, then the status. If the machine is wiped between chats, the work and the record must leave it: a push needs approval, so settle that at the start.

Worst case, one package's unfinished work is lost, never the run.

## Keep repeated text stable

Many runtimes charge less for a prompt that starts the same as a recent one. Start each brief with the fixed text from briefs.md, unchanged, and put what varies last. Don't put dates or counters near the top. Send independent tool calls together.

## Why it works this way

- Dropping old tool output can work as well as summarising it, at about half the cost of keeping it all, in tests of coding agents: [The Complexity Trap](https://arxiv.org/abs/2508.21433).
- Models use the middle of a long context least well: [Lost in the Middle](https://arxiv.org/abs/2307.03172).
- Saving the intent before an action and checking before repeating it is write-ahead logging with idempotent retries, as databases and durable workflows do.
