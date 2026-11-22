"""The line for people: one page, references/line-map.md, and the rules for
messages to people, references/talking-to-people.md.

Rendered from assets/line.yaml by `render.py line`; nothing here changes
what agents read. The page follows GOV.UK's step by step pattern: numbered
steps named by their action, in the order they happen, with nothing vital
in an introduction. It holds, in order: the groups of steps as a picture,
each role's steps, each group's picture and steps (with the decision under
every step where a person decides), where a job can be, and every name.

Each duty is one step; step N is its group's Nth duty in line.yaml. Every
link is to a heading on the page. Emojis only group things: a group's icon,
and the hand that marks the highlighted role's steps.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from common import GENERATED, SKILL_ROOT, load_pack, plain_problems

PACKS = SKILL_ROOT / "assets" / "packs"
PAGE = SKILL_ROOT / "references" / "line-map.md"
RULES = SKILL_ROOT / "references" / "talking-to-people.md"
RULES_TEMPLATE = SKILL_ROOT / "assets" / "templates" / "talking-to-people.md"
WHERE = re.compile(r"\{\{where:(D[0-9]+)\}\}")
MAX_BOXES = 12
HAND = "✋"  # beside gold: the highlighted role decides here
GOLD = "classDef gold fill:#fde68a,stroke:#b45309,color:#111"
FRAME = "fill:none,stroke:#9ca3af,stroke-dasharray:4"
JOURNEY = "Where a job can be"


def anchor(heading: str) -> str:
    """The link GitHub gives a markdown heading."""
    return re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")


@dataclass(frozen=True)
class Step:
    """Where one duty sits for people: its group (lane), number and plain name."""

    lane: dict
    number: int
    name: str

    def heading(self) -> str:
        return f"Step {self.number}: {self.name}"

    def link(self) -> str:
        return f"#{anchor(self.heading())}"

    def chip(self) -> str:
        """The step as its group's icon and number, e.g. 🗓️ 10."""
        return f"{self.lane['icon']} {self.number}"


def group(line: dict, lane: dict) -> list[dict]:
    """A group's duties in line.yaml order."""
    return [d for d in line["duties"] if d["lane"] == lane["id"]]


def step_index(line: dict) -> dict[str, Step]:
    """Every duty's step, by duty ID."""
    return {
        duty["id"]: Step(lane, number, duty["plain"]["name"])
        for lane in line["lanes"]
        for number, duty in enumerate(group(line, lane), start=1)
    }


def title(lane: dict) -> str:
    """A group's plain name, with the line's name in brackets where it differs."""
    plain, own = lane["plain"]["name"], lane["name"]
    return plain if plain == own else f"{plain} ({own})"


def heading(lane: dict) -> str:
    """A group's icon and plain name."""
    return f"{lane['icon']} {lane['plain']['name']}"


def highlighted(line: dict, duty: dict) -> bool:
    """Whether a duty belongs to the role drawn in gold."""
    return bool(line["roles"][duty["role"]].get("highlight"))


def gold(nodes: list[str]) -> list[str]:
    """Mermaid lines that draw nodes in gold: the highlighted role's steps."""
    return [f"  {GOLD}", f"  class {','.join(nodes)} gold"] if nodes else []


def statuses_moved_to(line: dict, duty_id: str) -> list[dict]:
    """The statuses a duty's evidence moves a job to."""
    statuses = {s["id"]: s for s in line["statuses"]}
    moved = [m["to"] for m in line["transitions"] if m["evidence"] == duty_id and m["to"] in statuses]
    return [statuses[status_id] for status_id in dict.fromkeys(moved)]


def bundled_packs() -> list[tuple[str, dict]]:
    """Every pack bundled with the skill; loading one checks its facts' questions."""
    return [(path.parent.name, load_pack(path.parent)[0]) for path in sorted(PACKS.glob("*/pack.yaml"))]


# Where a job can be ---------------------------------------------------------


@dataclass(frozen=True)
class Journey:
    """The item journey: the forward moves, with the statuses a problem can be
    found in framed once, so two arrows show the way to being fixed and back."""

    boxes: list[tuple[str, str]]
    forward: list[tuple[str, str]]
    framed: list[str]
    gold: list[str]

    def mermaid(self) -> list[str]:
        return [
            "```mermaid",
            "flowchart TD",
            *[f'  {node}["{label}"]' for node, label in self.boxes],
            *[f"  {a} --> {b}" for a, b in self.forward],
            '  subgraph work[" "]',
            *[f"    {node}" for node in self.framed],
            "  end",
            f"  style work {FRAME}",
            '  work -.->|"problem"| returned',
            '  closed -.->|"problem"| returned',
            '  returned -.->|"fixed"| work',
            *gold(self.gold),
            "```",
        ]


def journey(line: dict) -> Journey:
    duties = {d["id"]: d for d in line["duties"]}
    closed = [s for s in line["statuses"] if s.get("closed")]
    closed_ids = {s["id"] for s in closed}

    def node(status_id: str) -> str:
        return "closed" if status_id in closed_ids else status_id.replace("-", "_")

    exits: dict[str, list[str]] = {}
    for m in line["transitions"]:
        if m["from"] is not None and m["evidence"] != "origin duty":
            exits.setdefault(m["from"], []).append(m["evidence"])
    waiting = [s["id"] for s in line["statuses"] if exits.get(s["id"]) and all(highlighted(line, duties[d]) for d in exits[s["id"]])]
    boxes = [
        (node(s["id"]), s["plain"]["name"] + (f" {HAND}" if s["id"] in waiting else ""))
        for s in line["statuses"]
        if s["id"] not in closed_ids
    ]
    boxes.append(("closed", " or ".join(s["plain"]["name"] for s in closed)))
    order = [node_id for node_id, _ in boxes]
    forward = list(dict.fromkeys(
        (node(m["from"]), node(m["to"]))
        for m in line["transitions"]
        if m["from"] not in (None, "returned") and m["to"] not in ("returned", "per origin")
    ))
    ends = [order.index(node(m["from"])) for m in line["transitions"] if m["to"] == "returned" and m["from"] not in closed_ids]
    ends += [order.index(node(status)) for status in line["returns"].values()]
    return Journey(boxes, forward, order[min(ends) : max(ends) + 1], [node(status) for status in waiting])


# The page -------------------------------------------------------------------


def groups_picture(line: dict) -> list[str]:
    """The groups in order: an optional one, a loop to the next stage, and the
    groups that run any time in a dashed frame."""
    chain = [lane for lane in line["lanes"] if lane["place"] != "side"]
    side = [lane for lane in line["lanes"] if lane["place"] == "side"]
    repeating = [lane for lane in chain if lane["place"] == "repeats"]
    arrows = []
    for before, lane, after in zip(chain, chain[1:], [*chain[2:], None]):
        if lane["place"] == "optional":
            arrows.append(f'  {before["id"]} -.->|"if needed"| {lane["id"]}')
            if after:
                arrows.append(f"  {before['id']} --> {after['id']}")
        else:
            arrows.append(f"  {before['id']} --> {lane['id']}")
    if repeating:
        arrows.append(f'  {repeating[-1]["id"]} -.->|"next stage"| {repeating[0]["id"]}')
    involved = [lane["id"] for lane in line["lanes"] if any(highlighted(line, d) for d in group(line, lane))]

    def box(lane: dict) -> str:
        return f'{lane["id"]}["{heading(lane)}' + (f" {HAND}" if lane["id"] in involved else "") + '"]'

    return [
        "```mermaid",
        "flowchart TD",
        *[f"  {box(lane)}" for lane in chain],
        *arrows,
        '  subgraph whenever["any time"]',
        *[f"    {box(lane)}" for lane in side],
        "  end",
        f"  style whenever {FRAME}",
        *gold(involved),
        "```",
    ]


def your_steps(line: dict, index: dict[str, Step]) -> list[str]:
    """Each role, then its steps by name, each linking to its step."""
    parts = []
    for role_id, role in line["roles"].items():
        steps = [index[d["id"]] for d in line["duties"] if d["role"] == role_id]
        if steps:
            parts.append(f"- {HAND + ' ' if role.get('highlight') else ''}**{role['name']}**")
            parts += [f"  - [{step.chip()} {step.name}]({step.link()})" for step in steps]
    return parts


def group_section(line: dict, lane: dict, index: dict[str, Step]) -> list[str]:
    """One group's steps as a picture, then a heading per step: who, and either
    the decision a person makes there or what it means and where the job goes."""
    roles = line["roles"]
    duties = list(enumerate(group(line, lane), start=1))
    link = "-->" if lane.get("ordered", True) else "~~~"  # unordered steps still stack, without arrows
    fixers = [n for n, d in duties if any(s["id"] == "returned" for s in statuses_moved_to(line, d["id"]))]
    returned = next(s for s in line["statuses"] if s["id"] == "returned")

    def who(duty: dict) -> str:
        return roles[duty["role"]]["name"] + (f" {HAND}" if highlighted(line, duty) else "")

    picture = [
        *[f'  s{n}["{n}. {d["plain"]["name"]}<br/>{who(d)}"]' for n, d in duties],
        *[f"  s{n} {link} s{n + 1}" for n in range(1, len(duties))],
        *([f'  fix["{returned["plain"]["name"]}"]'] if fixers else []),
        *[f'  s{n} -.->|"problem"| fix' for n in fixers],
        *gold([f"s{n}" for n, d in duties if highlighted(line, d)]),
    ]
    parts = [f"## {heading(lane)}", "", "```mermaid", "flowchart TD", *picture, "```"]
    for _, d in duties:
        decision = d.get("decide")
        if decision:
            rows = [
                f"**You decide:** {decision['question']}",
                f"**You get:** {decision['given']}",
                f"**A good answer:** {decision['good']}",
                f"**Then:** {decision['then']}",
            ]
        else:
            moved = " or ".join(s["plain"]["name"] for s in statuses_moved_to(line, d["id"]))
            rows = [d["plain"]["means"], *([f"**Then the job is:** {moved}"] if moved else [])]
        parts += ["", f"### {index[d['id']].heading()}", "", f"{who(d)} · {d['id']}", "", "  \n".join(rows)]
    return parts


def names(line: dict, index: dict[str, Step]) -> list[str]:
    """Every step, status, role, record and pack question by its plain name,
    with the line's own name in brackets."""
    roles = line["roles"]

    def entry(plain: dict, line_name: str) -> str:
        return f"- **{plain['name']}** ({line_name}). {plain['means']}"

    parts = ["## Names", "", "Each plain name, with the method's own name in brackets.", "", "### Steps", ""]
    parts += [
        f"- [{index[d['id']].chip()}]({index[d['id']].link()}) **{d['plain']['name']}** ({d['id']} {d['name']})"
        for d in line["duties"]
    ]
    parts += ["", "### Where a job is", ""]
    parts += [entry(s["plain"], s["name"]) for s in line["statuses"]]
    parts += [entry(f["plain"], f"{f['name']}, a flag") for f in line["flags"]]
    parts += ["", "### Roles", ""]
    parts += [entry(role["plain"], role["name"]) for role in roles.values()]
    parts += ["", "### Records", ""]
    parts += [entry(c["plain"], name) for name, c in line["contracts"].items()]
    parts += ["", "### Yes/no questions", "", "The questions the Sponsor answers when signing the yes/no answers, per kind of work."]
    for name, pack in bundled_packs():
        parts += ["", f"#### {name.capitalize()}", ""]
        parts += [f"- **{fact['question']}** ({fact['id']})" for fact in pack["facts"]]
    return parts


def page(line: dict) -> list[str]:
    index = step_index(line)
    parts = [
        f"# How the project runs, version {line['version']}",
        "",
        *groups_picture(line),
        "",
        "## Your steps",
        "",
        *your_steps(line, index),
    ]
    for lane in line["lanes"]:
        parts += ["", *group_section(line, lane, index)]
    parts += ["", f"## {JOURNEY}", "", *journey(line).mermaid(), "", *names(line, index)]
    return parts


def where_line(line: dict, step: Step) -> str:
    """A step as a message names it, linked by full URL so it opens when tapped."""
    url = f"{line['links']['base']}/{PAGE.relative_to(SKILL_ROOT).as_posix()}{step.link()}"
    return f"[{step.lane['plain']['name']} → step {step.number} '{step.name}']({url})"


def rules(line: dict) -> str:
    """The rules for messages to people, from their template: {{page}} is the
    page's URL, {{where:D<n>}} a step's where-line, and {{where_lines}} every one."""
    lines = {duty_id: where_line(line, step) for duty_id, step in step_index(line).items()}
    text = RULES_TEMPLATE.read_text(encoding="utf-8")
    text = text.replace("{{page}}", f"{line['links']['base']}/{PAGE.relative_to(SKILL_ROOT).as_posix()}")
    text = text.replace("{{where_lines}}", "\n".join(f"- {duty_id}: {where}" for duty_id, where in lines.items()))
    text = WHERE.sub(lambda match: lines.get(match.group(1), match.group(0)), text)
    return "\n".join([GENERATED, "", text.rstrip("\n"), ""])


def pages(line: dict) -> list[tuple[Path, str]]:
    """The page for people and the rules for messages to people, with their text."""
    return [(PAGE, "\n".join([GENERATED, "", *page(line), ""])), (RULES, rules(line))]


# Checks ---------------------------------------------------------------------


def problems(line: dict) -> list[str]:
    """Plain text that names the line's own words, pictures too big for a
    phone, and a highlighted role's step with no decision."""
    ids = {*line["roles"], *line["contracts"], *(s["id"] for s in line["statuses"])}
    ids |= {fact["id"] for _, pack in bundled_packs() for fact in pack["facts"]}
    ids = frozenset(word for word in ids if "-" in word or "_" in word)
    entries = [
        *[(f"lane {lane['id']}", lane["plain"]) for lane in line["lanes"]],
        *[(f"duty {d['id']}", d["plain"]) for d in line["duties"]],
        *[(f"status {s['id']}", s["plain"]) for s in line["statuses"]],
        *[(f"flag {f['id']}", f["plain"]) for f in line["flags"]],
        *[(f"role {role_id}", role["plain"]) for role_id, role in line["roles"].items()],
        *[(f"contract {name}", contract["plain"]) for name, contract in line["contracts"].items()],
        *[(f"duty {d['id']} decision", d["decide"]) for d in line["duties"] if "decide" in d],
    ]
    found = [problem for where, plain in entries for text in plain.values() for problem in plain_problems(where, text, ids)]
    found += [
        f"duty {d['id']}: {line['roles'][d['role']]['name']} decides here, so it needs a decision"
        for d in line["duties"]
        if highlighted(line, d) and "decide" not in d
    ]
    found += [
        f"{title(lane)}: {len(group(line, lane))} steps, more than {MAX_BOXES}; split the group"
        for lane in line["lanes"]
        if len(group(line, lane)) > MAX_BOXES
    ]
    duty_ids = {d["id"] for d in line["duties"]}
    found += [
        f"{RULES_TEMPLATE.name}: a where-line for {duty_id}, which isn't a duty"
        for duty_id in WHERE.findall(RULES_TEMPLATE.read_text(encoding="utf-8"))
        if duty_id not in duty_ids
    ]
    journey_boxes = len(journey(line).boxes)
    if journey_boxes > MAX_BOXES:
        found.append(f"Item journey: {journey_boxes} boxes, more than {MAX_BOXES}")
    return found
