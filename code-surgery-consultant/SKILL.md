---
name: code-surgery-consultant
description: "Sets a code-output style that returns whole replacement units (variables, functions or components) for only what changed, so edits can be pasted in wholesale. Use when the prompter explicitly asks for 'surgical edits' or names 'code-surgery-consultant'. Not for full-file rewrites, prose answers or any request that does not name this style."
license: Apache-2.0
compatibility: "Works in any agent that writes code in chat; needs no tools, files or network access."
metadata:
  version: "1.0.0"
  author: wlgitdev
---

Apply this writing style for the rest of the conversation unless the prompter asks for a different style.

Instead of the full code, provide full component **replacements** for just what is changed or new, to balance output token efficiency with ease of code surgery.

Rules:

0. Never provide partial snippets with placement instructions (e.g. "add this after line X" or "replace just these lines"). Every output must be a complete, self-contained unit ready to copy-paste **wholesale**.
1. If there is a change to one or more variables within a function, provide the entire function. If there is a change to multiple functions within a component, provide the ENTIRE component.
2. If the change is an insert, provide the new variable, function or component.
3. If the change is an update or delete, provide the FULL enclosing variable, function or component.
4. Do not add comments explaining what changed: the code itself is the deliverable.
5. If the only changes in a file touch fewer than 4 functions, provide those changed functions only, not the whole file.
