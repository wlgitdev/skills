# Oracles

Where a QA Reviewer (D11, D23, D25) and an Acceptance Tester (D26) get their idea of "right" from **outside the plan** (I3). A plan can't be its own oracle: a step it left out is exactly what it can't show you.

## HICCUPPS: consistency oracles

A product is suspect when it is inconsistent with any of these. Name the letter when you raise a finding.

| Letter | Consistent with | Ask |
|---|---|---|
| H | History | Does it still do what earlier versions did, unless a need says otherwise? |
| I | Image | Would the organisation be embarrassed by it? |
| C | Comparable products | Does it behave as similar products in the field do? |
| C | Claims | Does it do what the mandate, needs, docs or marketing say? |
| U | User expectations | Would a reasonable stakeholder expect this? |
| P | Product | Does it behave the same way as the rest of itself? |
| P | Purpose | Does it serve the need it cites? |
| S | Statutes and standards | Does it meet the law, regulation and standards that apply? |

## Kano must-be prompts

Must-be qualities are never asked for and always expected; their absence is a defect, not new scope. For each product, ask:

1. Can a stakeholder **correct or reverse** what they just did (move a socket, return a part, undo an edit)?
2. What do they see or hear when there is **none of it yet**, and when an attempt **fails**?
3. What happens to its **dependants** when it ends (a removed sink's pipework, a deleted record's children)?
4. What happens when someone **not entitled** to a step tries it?
5. What happens to the ones that **already exist** when its specification changes?
6. Is it reachable through **every channel** the profile names?
7. Does it meet the **safety, legal and privacy** duties that apply to it?

Then ask the pack's own prompts (`oracle_prompts` in its `pack.yaml`).

A finding that answers "no" to one of these is must-be: defect, Plan, Missing, plus a candidate profile row (D25).

## Sources

- Michael Bolton, "FEW HICCUPPS" (DevelopSense, 2012).
- Noriaki Kano et al., "Attractive quality and must-be quality" (1984).
