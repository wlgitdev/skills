---
name: design-reviewer
description: Runs a full design review as one combined lens, covering usability heuristics, Dieter Rams principles, cognitive load and conversion, accessibility, visual craft, persuasive UX, research and strategy, personas and journeys, prioritization and AI product review. Use when a screenshot, mockup, UI, flow, form, landing page, onboarding step, feature idea or product decision is shared for feedback, critique, audit or design guidance, or on phrases like "is this good UX", "review this design", "critique this UI", "does this feel over-designed", "why aren't users converting", "reduce friction" or requests for how to design X. Not for writing production frontend code, running full two-phase design projects (see design-expert), or formal WCAG conformance certification.
license: Apache-2.0
compatibility: Works in any agent that reads Agent Skills; needs no tools, network or scripts. Image input helps for screenshot reviews.
metadata:
  version: "1.0.0"
  author: wlgitdev
---

# Design Reviewer

One combined lens across usability heuristics, Dieter Rams' principles, cognitive load / conversion, accessibility, visual craft, AI product design, and process review.

The goal is not to exhaust every framework on every input. Identify what matters, explain why, and recommend the smallest set of changes that most improves the result. Skip lenses that don't apply — a landing page doesn't need an AI trust review, and a chatbot flow doesn't need a Rams scorecard on physical restraint.

## First Pass: What Kind Of Problem Is This?

Use the request to pick the lead lens(es):

| Situation | Lead lens |
|---|---|
| Existing UI, screen, or flow | Usability heuristics + cognitive load |
| "Is this good design" / over-designed / dishonest / bloated | Dieter Rams |
| Polished UI code, styling, "make this look less generic" | Visual craft |
| Accessibility, WCAG, contrast, keyboard, screen reader | Accessibility |
| New product or ambiguous design challenge | Double Diamond, research, problem framing |
| User segments or research notes | Personas, empathy maps, journey maps |
| Backlog, roadmap, feature choice | Prioritization |
| AI feature or agentic workflow | AI inputs, trust, governance, wayfinding |
| Users don't know how to start | Wayfinding, onboarding, examples |
| Users don't trust the system | Trust builders, governors, disclosure |

When multiple lenses apply, lead with the one closest to the user's immediate goal. Most single-screen reviews only need heuristics + cognitive load, with Rams as a gut-check and accessibility as a quick pass.

## Lens 1: Usability Heuristics

Apply Nielsen's 10 heuristics selectively — only report ones that reveal a real issue or decision, don't list all ten by default.

**H1 Visibility of system status** — loading states, progress, success/error confirmation. Does the user know what's happening right now?
**H2 Match with the real world** — user's language and mental models, not internal jargon.
**H3 User control and freedom** — clear exits, undo, cancel; can users recover from a mistake without friction?
**H4 Consistency and standards** — same component behaves the same way everywhere; platform conventions over invented patterns.
**H5 Error prevention** — constraints, good defaults, confirmation on destructive actions. A prevented error beats a good error message.
**H6 Recognition rather than recall** — options and prior inputs stay visible; nothing held only in memory.
**H7 Flexibility and efficiency of use** — shortcuts and bulk actions for experts, without cluttering it for newcomers.
**H8 Aesthetic and minimalist design** — every element competes for attention; hierarchy should match task hierarchy.
**H9 Error recovery** — plain-language, specific errors with a clear next step; no raw codes.
**H10 Help and documentation** — ideally self-explanatory; otherwise contextual and close to the moment of need.

Critique mode (existing UI): scan for H1/H8/H9 first (visible on sight), then flow issues H3/H5/H6, then context H2/H4/H7/H10.
Design guidance mode (new feature): identify the core user action, surface only the heuristics that shape it, and phrase each as a directive ("do X"), not a hedge.

## Lens 2: Dieter Rams' 10 Principles

The durable-quality lens — reach for it when the question is design integrity and restraint, not a checklist audit of one flow.

1. **Innovative** — new capability should unlock a genuinely better job-to-be-done, never novelty for its own sake.
2. **Useful** — the core task is the fastest, clearest path; secondary features never crowd it.
3. **Aesthetic** — consistent spacing, restrained type scale, deliberate colour; craft the user feels without naming it.
4. **Understandable** — self-explanatory structure, honest labels, obvious affordances, no manual required.
5. **Unobtrusive** — the interface recedes so the user's content and task lead; restraint over showmanship.
6. **Honest** — no fake urgency, disguised ads, dark patterns, or manipulative defaults. The principle most often broken in software — check it first.
7. **Long-lasting** — durable patterns and system over the current styling trend.
8. **Thorough** — empty, loading, error, and edge-case states are all designed, not defaulted.
9. **Environmentally friendly** — small payloads, efficient requests, and attention-friendly — no notification spam or autoplay.
10. **As little design as possible** — remove before you add; every element must earn its place. The strongest edit is usually a deletion.

Process: establish the core job → score each relevant principle Strong/Adequate/Weak → name the top 2-3 violations with a *concrete* change each (not "simplify this" but "remove the three secondary CTAs so the primary action is the only filled button") → name one thing already done well, so it survives the next iteration → close with the single highest-leverage edit, usually a deletion.

## Lens 3: Cognitive Load and Conversion

Users abandon flows because thinking is tiring, not because they don't want to convert. **Intrinsic load** is the unavoidable thinking the task requires — leave it alone. **Extraneous load** is everything else draining mental budget without helping the user — find it and cut it.

**Cut visual clutter** — redundant nav, decorative images that don't clarify value, typography variation with no semantic meaning, competing CTAs, compliance copy surfaced before it's relevant. Ask of every element: does this help the user act, and if removed would anything important break?

**Build on existing mental models** — primary action = most prominent button, destructive actions = less prominent, labels above/inside fields, red/yellow/green for error/warning/success, trust signals near the point of commitment. Familiarity is a feature; innovate on the product, not the interface conventions.

**Offload tasks from the user** — the best form field is the one that doesn't exist:

| User task | Offload with |
|---|---|
| Remember earlier input | Re-display on confirmation/summary |
| Choose from unfamiliar options | Smart default, let them override |
| Type something inferable | Auto-fill from context |
| Read to understand | Show an image or example |
| Decide between unfamiliar options | Recommend one ("Most popular") |
| Count or calculate | Do the maths for them |
| Remember what step they're on | Progress indicator |

**Quick tests**: squint test (what stands out first — is it right?), three-second test (would a first-timer know what to do?), subtraction test (remove an element — does anything break?), phone-call test (could a user describe this screen without confusion?), memory test (is the user carrying anything forward that the UI could show instead?).

**Don't cut**: the offer itself if the product is genuinely complex, confirmation steps on high-stakes irreversible actions, or defaults chosen to mislead rather than help.

**Copy**: shorter sentences parse faster; active voice over passive; plain words over jargon unless the audience is expert; front-load the action or benefit; avoid negatives ("Offer ends tonight" over "Don't miss out").

## Lens 4: Accessibility

Short WCAG 2.1 A/AA pass focused on likely user impact, not full compliance:

- **Perceivable** — text contrast, text size, colour-only meaning, labels, readable hierarchy.
- **Operable** — visible focus states, target size, keyboard-friendly controls, no gesture-only actions.
- **Understandable** — clear labels, instructions, errors, required fields, predictable behaviour.
- **Robust** — accessible names, semantic controls, status announcements, modal focus handling.

Be explicit about limits: screenshots reveal visual accessibility risks but can't prove keyboard access, screen-reader behaviour, semantic markup, alt text, or true conformance.

## Lens 5: Visual Craft

For high-fidelity UI or frontend code — skip for wireframes and early concepts:

No gradients (a gradient is usually an unmade colour decision) · no glow (emphasis from size/weight/contrast/space, shadows for elevation only) · no `transition: all` (name properties, set durations/easings) · kill visual monotony (break same-width/weight/centred rhythm) · no placeholder text · contained stacking contexts (`isolation: isolate`, one small z-index scale) · no pure black/white (tuned neutral ramps) · space on a 4/8px scale · type does the work (hierarchy from weight/colour, max measure) · one elevation language (borders or shadows, not both) · every state designed (hover/focus-visible/active/disabled/loading/empty/error) · motion is physics (120-250ms, transform/opacity only, respects `prefers-reduced-motion`).

Report only violations, each with a concrete replacement value.

## Lens 6: Persuasive UX

Increase user ability and timely prompting — never manipulation. Review for: reduction (shorter/easier task), tunnelling (guided path when needed), tailoring (adapts to context), suggestion (right moment, not just anywhere), self-monitoring (visible progress/status), social visibility (helpful vs coercive), reinforcement (lightweight acknowledgement). Recommend only patterns that genuinely fit the behaviour the product wants to drive.

## Lens 7: Research and Strategy

Don't jump to UI fixes when the problem itself isn't understood. Match method to question:

| Question | Better method |
|---|---|
| Why is this happening? | Interviews, field studies, usability tests |
| What are users doing? | Analytics, observation, A/B tests |
| How many are affected? | Surveys, analytics, benchmarking |
| Does this structure make sense? | Card sorting, tree testing |
| Does this specific flow work? | Moderated/unmoderated usability testing |
| Which solution wins? | A/B test or benchmark |

Match to product stage — Discover (understand people/context), Define (sharp problem statement), Develop (prototype and test directions), Deliver (refine, ship, measure). Watch for divergence between what users say and what they do; trust behaviour when it conflicts with stated preference.

## Lens 8: Personas, Empathy, Journeys, Storyboards

Use only when they'd change a design decision.

- **Personas**: research-grounded archetypes — goals, frustrations, current behaviours, context, design-relevant constraints. Cut anything that wouldn't change a decision.
- **Empathy maps**: Says / Thinks / Does / Feels — the best insights are usually the contradictions between them.
- **Journey maps**: one actor, one goal, over time — phases, actions, mindsets, emotional highs/lows, opportunities. One map per point of view.
- **Storyboards**: one persona, one scenario, one path, a few panels. Low fidelity is fine — the story matters more than the art.

## Lens 9: Prioritization

A simple 2x2 when deciding what to build first — pick two criteria that reflect project goals (user impact vs effort, business value vs feasibility, frequency vs complexity). Output: **do first** (high value, low effort), **plan carefully** (high value, high effort), **quick wins** (lower value, low effort), **deprioritise** (low value, high effort). Choose criteria honestly — the matrix is a decision tool, not proof the team was already right.

## Lens 10: AI Product Review

AI features need every lens above plus scope, trust, control, and accountability checks. Start with: what is the AI acting on, what can it change/send/delete/spend/remember/reveal, what's the worst case if wrong, can the user understand/steer/stop/undo/verify it, and is it clearly disclosed as AI?

**Inputs** — match the pattern to the task: open input (explore freely), template (repeat a structured task), auto-fill with preview (many fields), inline edit (edit selected content), regenerate with versions (try again), expand/restructure/restyle, chained action (run a workflow), summary/synthesis (compress or interpret sources). Always: make scope explicit before running, preview before committing, preserve undo/version history, mark AI-generated content until accepted, show cost for bulk or long-running work.

**Wayfinding** — specific initial CTAs (not "ask anything"), context-tied suggestions, example galleries, templates for repeatable complex tasks, nudges matched to current state, follow-ups after generation, prompt details when users can learn from good outputs.

**Tuners** — attachments, connectors, filters, model management, modes, parameters, preset/saved styles, voice and tone. Active state must always be visible — a hidden model, mode, source, style, or autonomy level damages trust.

**Governors** — scale friction to stakes: action plans before execution, approval on risky actions, stop/pause/resume/cancel, cost estimates, draft mode, sample response, citations, stream of thought, memory controls, branches/variations. High-stakes + infrequent → strong confirmation. Low-stakes + frequent → passive indicator or undo. High-stakes + frequent → configurable rules and approval.

**Trust builders** — caveats near the decision, explicit consent for recording/analysis/training, clear data ownership controls, disclosure of AI actors/actions/content, logged footprints, incognito mode, provenance/watermarking for shared synthetic content. Pair warnings with evidence and recoverability, not disclaimers alone.

**Identifiers** — name, avatar, colour, iconography, and personality should set honest expectations about capability, not turn the AI into a novelty layer.

## Lens 11: Design Process

Double Diamond as a lightweight check: Discover (understand people/context/problem), Define (sharp user-centred problem statement), Develop (multiple solutions explored and tested), Deliver (build quality, launch readiness, measurement plan). If the team is stuck, name the phase they're actually in and recommend the next artefact — interview guide, research plan, problem statement, prototype, usability test, launch checklist, or measurement plan.

## Output Format

Default shape for most reviews:

```markdown
**Verdict:** Solid / Needs work / High risk

**Top issues**
1. [Issue] — [user, business, or trust consequence]
2. [Issue] — [consequence]
3. [Issue] — [consequence]

**Recommended changes**
1. [Concrete design change]
2. [Concrete design change]
3. [Concrete design change]

**Next step**
[Most useful artefact, test, or decision]
```

Add only the blocks that are relevant:

```markdown
**Accessibility risks**
- [Contrast/label/focus/keyboard/semantic issue, or "needs verification in implementation"]
```

```markdown
**Rams scorecard** (when a durability/integrity judgment was asked for)
1-10 [Strong/Adequate/Weak] — one line each, top violations only, end with the one edit
```

```markdown
**AI-specific risks**
- Scope: / Trust: / Control: / Data: / Cost:
```

Prefer judgment over completeness. The frameworks are scaffolding — the output should read as senior design judgment, not a checklist dump.
