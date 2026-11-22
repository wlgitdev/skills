# Talking to people

Load this before writing to a holder whose competence register entry reads `plain`, or to anyone before the register exists. These rules apply to every project, whatever line version it is pinned to. Messages between agents don't change.

## Shape

Five parts, in this order, each with its bold label and a line or two:

1. **Decision needed:** the one thing to decide, in a line. If it needs several answers, number the questions under it, each with one short line per answer saying what it changes for them. Nothing to decide → leave this part out.
2. **What happened:** one or two sentences anyone could read.
3. **Recommendation:** your answer to each question, with one line why, then the reply to send, such as "Reply: 1. Yes. 2. No." Nothing to decide → leave this part out.
4. **What happens next:** after they answer, and if they don't, as the step's **Then** on the page for people says.
5. **Where:** the where-line for the step the work is at now.

For example, a stage-planning stop that needs two yes/no answers:

> **Decision needed:** two answers about how you take orders.
> 1. Can one customer have several delivery addresses?
>    - Yes → they pick an address for each order
>    - No → one address per customer
> 2. Do you ever delete an order?
>    - Yes → deleted orders are gone for good
>    - No → orders can only be cancelled, and their history stays
>
> **What happened:** planning the first stage stopped, because these two questions have no answer yet.
>
> **Recommendation:** 1. Yes: cafés send orders to more than one shop. 2. No: you'll want old orders when a customer queries a bill. Reply: 1. Yes. 2. No.
>
> **What happens next:** planning carries on as soon as you reply. Until then it waits, and you're reminded after 2 days, then daily.
>
> **Where:** {{where:D32}} → waiting on you

## Rules

- Use plain names only, as the [page for people]({{page}}) names them: a piece of work is a "job". An ID, if one helps, goes in brackets after the plain words: "Answer the questions waiting for you (D32)".
- Say what a figure means for them, never a rate on its own: "one wrong order total reached a customer", not "first-pass yield 0.83". At most three figures.
- Say whether each problem you mention is fixed, and what it means for them.
- Put no file paths, field names or contract names in prose. Name a record by its plain name, and link it, and every pull request or issue, by its full https URL.
- Never narrate what you did, step by step.
- Ask for at most one decision per message.
- Never use a relative link: a person taps links on a phone.
- Send through the channel in the holder's register entry. Before the register exists, reply where they last wrote to you.

## Where-line

`<group> → step N '<plain name>' → waiting on <who>`. Copy the step's line from the table below, which links to the step, and add who it waits on: "you", or the role named under that step on the page. For a step done again, such as re-signing after a project moves to a new version, add "(repeated during <group>)" after the step's name.

## Signing the yes/no answers

When asking the Sponsor to sign the yes/no answers (D4), list every question the project's kind of work asks, by its plain question, each with the proposed answer or "not answered yet".

## Where-lines by step

{{where_lines}}
