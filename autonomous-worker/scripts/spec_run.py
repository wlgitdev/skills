#!/usr/bin/env python3
"""Keep a spec run's record, so the coordinator never loads the whole spec.

  spec_run.py init SPEC RECORD          make the record from the spec's phases
  spec_run.py next RECORD               what to do now, limits and approvals
  spec_run.py slice SPEC NAME           one phase (P3) or one heading's section
  spec_run.py worker RECORD PKG ROLE    count a worker, BEFORE starting it
  spec_run.py save RECORD PKG [...]     save a package; copies a phase's status to the spec
  spec_run.py agree RECORD              accept a spec the prompter has changed

SPEC is Markdown with one fenced yaml block per phase holding at least
`phase: P<n>`, `status:` and `depends_on:`. PKG is a phase (P3) or a part of
one (P3.1), which exists only in the record. Python 3.9+, standard library
only. Exits 2 with a reason, changing nothing, whenever it isn't sure.
"""
from __future__ import annotations

import argparse
import graphlib
import hashlib
import json
import os
import re
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

STATUSES = ("not-started", "in-progress", "paused", "done", "benched")
ROLES = {"designer": "brain", "tester": "brain", "inspector": "brain", "redesigner": "brain", "builder": "brawn"}
# Fields that change as the work goes on. Any other change to the spec needs the prompter's yes.
PROGRESS_FIELDS = ("status", "status_note", "updated", "situation", "assessment")


class Refused(Exception):
    """The request breaks a rule, or a file can't be read with certainty."""


# ---------- the spec ----------


@dataclass
class Block:
    """The top-level `key: value` lines of one YAML block, by line number."""

    lines: list[str]
    start: int
    end: int

    def __post_init__(self):
        self.at = {}
        for i in range(self.start, self.end):
            key = re.match(r"(\w+):(?=\s|$)", self.lines[i])
            if key:
                self.at.setdefault(key[1], i)

    def raw(self, key: str) -> str:
        return self.lines[self.at[key]].split(":", 1)[1].strip() if key in self.at else ""

    def get(self, key: str) -> str:
        raw = self.raw(key)
        quoted = re.match(r"""(["'])(.*?)\1\s*(#.*)?$""", raw)
        return quoted[2] if quoted else re.split(r"(?:^|\s)#", raw)[0].strip()

    def phase_ids(self, key: str) -> list[str]:
        """Read `[P1, P2]` or an indented `- P1` list."""
        if key not in self.at:
            raise Refused(f"line {self.start + 1}: the phase block has no {key}")
        value = self.get(key)
        inline = re.fullmatch(r"\[(.*)\]", value)
        if inline:
            items = [item.strip(" \"'") for item in inline[1].split(",") if item.strip()]
        elif not value:
            items = []
            for line in self.lines[self.at[key] + 1 : self.end]:
                item = re.match(r"\s*-\s+([^\s#]+)", line)
                if not item:
                    break
                items.append(item[1].strip("\"'"))
        else:
            items = [value]
        if not all(re.fullmatch(r"P\d+", item) for item in items) or not (inline or items):
            raise Refused(f"line {self.at[key] + 1}: can't read {key} as a list of phases")
        return items

    def set(self, key: str, value: str) -> None:
        """Replace a one-line value; an absent field stays absent."""
        if key not in self.at:
            return
        i = self.at[key]
        continues = i + 1 < self.end and re.match(r"\s+\S", self.lines[i + 1])
        if continues or re.match(r"[|>]", self.raw(key)):
            raise Refused(f"line {i + 1}: {key} isn't on one line; put it on one line first")
        ending = re.search(r"\r?\n?$", self.lines[i])[0]
        self.lines[i] = f"{key}: {value}{ending}"


class Spec:
    def __init__(self, path: Path):
        self.path = path
        try:
            with path.open(encoding="utf-8", newline="") as file:
                self.lines = file.read().splitlines(keepends=True)
        except (OSError, UnicodeDecodeError) as error:
            raise Refused(f"can't read the spec: {error}") from error
        self.headings: list[tuple[int, int, str]] = []  # line, level, title
        self.top = Block(self.lines, 0, 0)
        self.phases: dict[str, Block] = {}
        self.handoffs: dict[str, Block] = {}
        self._scan()
        self._check_phases()

    def _scan(self) -> None:
        first = 0
        if self.lines and self.lines[0].strip() == "---":
            first = next((i for i, line in enumerate(self.lines[1:], 1) if line.strip() == "---"), 0)
            if not first:
                raise Refused("the spec's top properties have no closing ---")
            self.top = Block(self.lines, 1, first)
            first += 1
        fence, opened, info = "", 0, ""
        for i in range(first, len(self.lines)):
            line = self.lines[i]
            mark = re.match(r" {0,3}(`{3,}|~{3,})\s*(\S*)", line)
            if fence:
                if mark and mark[1].startswith(fence) and not mark[2]:
                    if info in ("yaml", "yml"):
                        self._add_block(Block(self.lines, opened + 1, i))
                    fence = ""
            elif mark:
                fence, opened, info = mark[1], i, mark[2].lower()
            else:
                heading = re.match(r"(#{1,6})\s+(.+?)\s*$", line)
                if heading:
                    self.headings.append((i, len(heading[1]), heading[2]))
        if fence:
            raise Refused(f"line {opened + 1}: this code block is never closed")

    def _add_block(self, block: Block) -> None:
        for key, found in (("phase", self.phases), ("handoff", self.handoffs)):
            if key in block.at:
                name = block.get(key)
                if name in found:
                    raise Refused(f"line {block.start + 1}: a second {key} block for {name}")
                found[name] = block

    def _check_phases(self) -> None:
        self.depends = {}
        for name, block in self.phases.items():
            if not re.fullmatch(r"P\d+", name):
                raise Refused(f"line {block.start + 1}: phase must be P<number>, not {name!r}")
            if block.get("status") not in STATUSES:
                raise Refused(f"{name}: status must be one of {', '.join(STATUSES)}")
            self.depends[name] = block.phase_ids("depends_on")
        unknown = {d for needed in self.depends.values() for d in needed} - set(self.phases)
        if unknown:
            raise Refused(f"depends_on names phases that don't exist: {', '.join(sorted(unknown))}")
        try:
            graphlib.TopologicalSorter(self.depends).prepare()
        except graphlib.CycleError as error:
            raise Refused(f"phases depend on each other in a circle: {' > '.join(error.args[1])}") from error

    @property
    def end_to_end(self) -> str:
        """The phase whose proof always stays with the accountable person."""
        return ([p for p, block in self.phases.items() if block.get("band") == "mvp"] or list(self.phases))[-1]

    def section(self, name: str) -> tuple[int, int]:
        """First and last line numbers of a phase's or heading's section."""
        if name in self.phases:
            inside = [k for k, (i, _, _) in enumerate(self.headings) if i < self.phases[name].start]
            matches = inside[-1:]
        else:
            matches = [k for k, (_, _, title) in enumerate(self.headings) if title.lower() == name.lower()]
        if len(matches) != 1:
            titles = "\n".join(f"  {'#' * level} {title}" for _, level, title in self.headings)
            raise Refused(f"{len(matches)} sections are called {name!r}. Headings:\n{titles}")
        start, level, _ = self.headings[matches[0]]
        end = next((i for i, other, _ in self.headings if i > start and other <= level), len(self.lines))
        return start + 1, end

    def fingerprint(self) -> str:
        blocks = [self.top, *self.phases.values(), *self.handoffs.values()]
        moving = {block.at[key] for block in blocks for key in PROGRESS_FIELDS if key in block.at}
        fixed = "\n".join(line.rstrip() for i, line in enumerate(self.lines) if i not in moving)
        return hashlib.sha256(fixed.encode()).hexdigest()[:16]

    def show_progress(self, package: str, status: str, note: str, overall: str) -> None:
        """Write one phase's progress in the spec's own fields and words."""
        self.phases[package].set("status", status)
        if package in self.handoffs:
            self.handoffs[package].set("situation", quoted(note or status))
        self.top.set("status", overall)
        self.top.set("status_note", quoted(f"{package} {status}" + (f": {note}" if note else "")))
        self.top.set("updated", date.today().strftime("%d/%m/%Y"))


def quoted(text: str) -> str:
    return json.dumps(" ".join(text.split()), ensure_ascii=False)


# ---------- the record ----------


def new_package(status: str) -> dict:
    return {"status": status, "step": "", "note": "", "where": "", "tests": "", "builds": 0,
            "redesigns": 0, "pending": [], "decided": [], "signed_by": ""}


def new_record(spec_path: str, phases: int) -> dict:
    """Limits are defaults: the prompter or the spec may set others."""
    builds = 3
    return {
        "spec": spec_path,
        "spec_fingerprint": "",
        "models": {"brain": "", "brawn": ""},
        "runtime": "",
        "approved": [],
        "inspector_may_sign": [],
        "limits": {"builds_per_design": builds, "redesigns": 1, "brain": 2 + 2 * phases, "brawn": builds * phases},
        "used": {"brain": 0, "brawn": 0},
        "packages": {},
    }


class Run:
    """The record and its spec, with the rules for changing both."""

    def __init__(self, path: Path, record: dict):
        self.path, self.record, self.packages = path, record, record["packages"]
        self.spec = Spec(path.parent / record["spec"])

    @classmethod
    def load(cls, path: Path) -> Run:
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
            missing = new_record("", 0).keys() - record.keys()
            for package in record.get("packages", {}).values():
                missing |= new_package("").keys() - package.keys()
        except (OSError, ValueError, AttributeError) as error:
            raise Refused(f"can't read the record {path}: {error}") from error
        if missing:
            raise Refused(f"the record {path} has lost: {', '.join(sorted(missing))}")
        return cls(path, record)

    @classmethod
    def create(cls, spec_path: Path, path: Path) -> Run:
        if path.exists():
            raise Refused(f"{path} exists; carry on with `next`")
        phases = len(Spec(spec_path).phases)
        if not phases:
            raise Refused("no phase blocks in this spec; write a packages file first (references/spec-kinds.md)")
        path.parent.mkdir(parents=True, exist_ok=True)
        relative = os.path.relpath(spec_path.resolve(), path.parent.resolve())
        run = cls(path, new_record(Path(relative).as_posix(), phases))
        run.agree()
        return run

    def agree(self) -> None:
        """Take the spec as it stands, its phases' statuses included."""
        gone = [p for p in self.packages if p.split(".")[0] not in self.spec.phases]
        if gone:
            raise Refused(f"the spec no longer has {', '.join(gone)}; bench a phase rather than delete it")
        for name, block in self.spec.phases.items():
            package = self.packages.setdefault(name, new_package("not-started"))
            if package["status"] != block.get("status"):
                package.update(status=block.get("status"), signed_by="")
                if package["status"] == "done":
                    package["signed_by"] = "accountable (in the spec)"
        self.record["spec_fingerprint"] = self.spec.fingerprint()
        self.store()

    def store(self) -> None:
        write(self.path, json.dumps(self.record, indent=1, ensure_ascii=False) + "\n")

    def check_in_step(self) -> None:
        if self.spec.fingerprint() != self.record["spec_fingerprint"]:
            raise Refused("the spec's text changed since it was agreed. Ask the prompter; if they made or accept "
                          "the change, run `agree` and have the tester recheck the locked tests")
        for name, block in self.spec.phases.items():
            ours, theirs = self.packages[name]["status"], block.get("status")
            if ours != theirs:
                raise Refused(f"{name} is {ours} in the record but {theirs} in the spec. If a save was cut off, "
                              f"run `save RECORD {name}` with no options; if the prompter changed the spec, run `agree`; "
                              "not sure: ask them")

    def package(self, name: str) -> dict:
        """Find a package; naming a new part of a known phase adds it."""
        if self.spec.phases.keys() - self.packages.keys():
            raise Refused("the spec has new phases. Ask the prompter; if they accept them, run `agree`")
        phase, dot, part = name.partition(".")
        if phase not in self.packages or (dot and not part.isdigit()):
            raise Refused(f"no package {name}; phases are {', '.join(self.spec.phases)}")
        return self.packages.setdefault(name, new_package("not-started"))

    def parts(self, phase: str) -> dict:
        return {name: p for name, p in self.packages.items() if name.startswith(f"{phase}.")}

    def unmet(self, name: str) -> list[str]:
        return [d for d in self.spec.depends[name.split(".")[0]] if self.packages[d]["status"] != "done"]

    def ready(self) -> list[str]:
        return [p for p in self.spec.phases if self.packages[p]["status"] == "not-started" and not self.unmet(p)]

    def overall(self) -> str:
        statuses = {self.packages[p]["status"] for p in self.spec.phases}
        if statuses <= {"done", "benched"}:
            return "done" if "done" in statuses else "benched"
        if statuses == {"not-started"}:
            return "not-started"
        return "in-progress" if "in-progress" in statuses or self.ready() else "paused"

    def start_worker(self, name: str, role: str) -> None:
        self.check_in_step()
        package, limits, used, kind = self.package(name), self.record["limits"], self.record["used"], ROLES[role]
        if not self.record["models"][kind]:
            raise Refused(f"no {kind} model approved; ask the prompter once, then fill in models in the record")
        if package["status"] in ("done", "benched"):
            raise Refused(f"{name} is {package['status']}")
        if role in package["pending"]:
            raise Refused(f"a {role} was already started for {name}. Look for it and its reply file first; "
                          f"then save {name} --finished {role}")
        if used[kind] >= limits[kind]:
            raise Refused(f"LIMIT: all {limits[kind]} {kind} workers used. Stop and report")
        if role == "builder":
            if not package["tests"]:
                raise Refused(f"{name} has no locked tests; save them first with --tests")
            if package["builds"] >= limits["builds_per_design"]:
                raise Refused(f"LIMIT: {name} failed {package['builds']} builds. Start a redesigner, "
                              "or if that's used too, pause it and tell the prompter")
            package["builds"] += 1
        if role == "redesigner":
            if package["redesigns"] >= limits["redesigns"]:
                raise Refused(f"LIMIT: {name} has been redesigned already. Pause it and tell the prompter")
            package["redesigns"] += 1
            package["builds"] = 0
        used[kind] += 1
        package["step"] = role
        package["pending"].append(role)
        self.set_status(name, "in-progress")

    def save(self, name: str, args: argparse.Namespace) -> None:
        package = self.package(name)
        for field in ("step", "where", "tests"):
            if getattr(args, field) is not None:
                package[field] = getattr(args, field)
        if args.decided:
            package["decided"].append(args.decided)
        if args.starting:
            if args.starting in package["pending"]:
                raise Refused(f"{args.starting!r} is already pending: check whether it happened before doing it again")
            package["pending"].append(args.starting)
        if args.finished:
            if args.finished not in package["pending"]:
                raise Refused(f"{args.finished!r} isn't pending for {name}; pending: {package['pending']}")
            package["pending"].remove(args.finished)
        if args.status in ("paused", "benched") and not args.note:
            raise Refused(f"{args.status} needs --note saying where it stopped and why")
        if args.status == "done":
            self.sign(name, package, args.signed_by)
        self.set_status(name, args.status or package["status"], args.note)

    def sign(self, name: str, package: dict, signer: str | None) -> None:
        unfinished = [part for part, p in self.parts(name).items() if p["status"] not in ("done", "benched")]
        if unfinished or package["pending"]:
            raise Refused(f"{name} still has unfinished: {', '.join(unfinished + package['pending'])}")
        if not signer:
            raise Refused("done needs --signed-by accountable, or inspector where that was handed over")
        if signer == "inspector":
            if name in self.spec.phases and name not in self.record["inspector_may_sign"]:
                raise Refused(f"the prompter hasn't handed {name}'s sign-off to the inspector; pause it at step proof")
            if name == self.spec.end_to_end:
                raise Refused(f"{name} is the end-to-end proof: only the accountable person signs it")
            if package["step"] != "inspector":
                raise Refused(f"no inspector has looked at {name} since its last change")
        package["signed_by"] = signer

    def set_status(self, name: str, status: str, note: str | None = None) -> None:
        """Save the record first, then the spec: if cut off between them, the record is ahead."""
        if status in ("in-progress", "done") and self.unmet(name):
            raise Refused(f"{name} depends on {', '.join(self.unmet(name))}, not done yet")
        package, phase = self.packages[name], name.split(".")[0]
        if note is not None or status != package["status"]:
            package["note"] = note or ""
        package["status"] = status
        if status != "done":
            package["signed_by"] = ""
        if name != phase and status == "in-progress":
            self.packages[phase].update(status=status, note="", signed_by="")
        shown = self.packages[phase]
        self.spec.show_progress(phase, shown["status"], shown["note"], self.overall())
        self.store()
        write(self.spec.path, "".join(self.spec.lines))

    def describe(self) -> str:
        self.check_in_step()
        record, phases = self.record, self.spec.phases
        by_status = {s: [p for p in phases if self.packages[p]["status"] == s] for s in STATUSES}
        out = [f"run: {self.overall()}; done {len(by_status['done'])} of {len(phases)}"]
        for phase in by_status["in-progress"]:
            out.append(self.line("RESUME", phase))
            out += [self.line("  part", part) for part, p in self.parts(phase).items() if p["status"] != "done"]
        out += [self.line("READY", phase) for phase in self.ready()]
        out += [self.line("WAITING", phase) for phase in by_status["paused"]]
        later = [phase for phase in by_status["not-started"] if self.unmet(phase)]
        out += [f"BLOCKED {phase}: needs a benched phase" for phase in later
                if set(self.unmet(phase)) & set(by_status["benched"])]
        out.append(f"later: {', '.join(later) or 'none'}")
        spent = ", ".join(f"{kind} {record['used'][kind]}/{record['limits'][kind]}" for kind in ("brain", "brawn"))
        out.append(f"workers used: {spent}; models: {json.dumps(record['models'], ensure_ascii=False)}")
        out.append(f"runtime: {record['runtime'] or 'not recorded'}")
        out.append("approved outside actions: " + ("; ".join(record["approved"]) or "none"))
        out.append(f"inspector may sign: {', '.join(record['inspector_may_sign']) or 'nothing'}")
        out.append("Rules not in view? Reread autonomous-worker's SKILL.md before acting.")
        return "\n".join(out)

    def line(self, label: str, name: str) -> str:
        package, phase = self.packages[name], name.split(".")[0]
        first, last = self.spec.section(phase)
        facts = {"responsible": self.spec.phases[phase].get("responsible"), "step": package["step"],
                 "builds": package["builds"], "pending": ", ".join(package["pending"]), "tests": package["tests"],
                 "where": package["where"], "note": package["note"]}
        shown = "; ".join(f"{key}: {value}" for key, value in facts.items() if value)
        return f"{label} {name} (spec lines {first}-{last}) {shown}"


def write(path: Path, text: str) -> None:
    """Replace the file in one move, so a cut-off never leaves half of it."""
    path = path.resolve()  # keep a symlink a symlink
    draft = path.with_name(path.name + ".tmp")
    with draft.open("w", encoding="utf-8", newline="") as file:
        file.write(text)
    os.replace(draft, path)


def parse(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)

    def command(name: str, *arguments: str) -> argparse.ArgumentParser:
        sub = commands.add_parser(name)
        for argument in arguments:
            sub.add_argument(argument, type=Path if argument in ("spec", "record") else str)
        return sub

    command("init", "spec", "record")
    command("next", "record")
    command("slice", "spec", "name")
    command("worker", "record", "package").add_argument("role", choices=ROLES)
    command("agree", "record")
    save = command("save", "record", "package")
    save.add_argument("--status", choices=STATUSES)
    save.add_argument("--signed-by", choices=("inspector", "accountable"), help="needed for done")
    save.add_argument("--step", choices=("check", "proof"), help="worker steps are set by `worker`")
    save.add_argument("--note", help="where it stands, in a line; a phase's note also goes in the spec")
    save.add_argument("--where", help="branch, commit, link: where the work is")
    save.add_argument("--tests", help="the locked tests: path and commit or checksum")
    save.add_argument("--decided", help="log a choice made without the prompter")
    save.add_argument("--starting", help="an outside action, saved before doing it")
    save.add_argument("--finished", help="a pending worker or action that is over")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse(argv)
    try:
        if args.command == "slice":
            spec = Spec(args.spec)
            first, last = spec.section(args.name)
            print("".join(spec.lines[first - 1 : last]), end="")
            return 0
        run = Run.create(args.spec, args.record) if args.command == "init" else Run.load(args.record)
        if args.command == "agree":
            run.agree()
        elif args.command == "worker":
            run.start_worker(args.package, args.role)
        elif args.command == "save":
            run.save(args.package, args)
        if args.command in ("init", "next", "agree"):
            print(run.describe())
        else:
            print(run.line("saved", args.package))
            print(f"After a compaction or in doubt: spec_run.py next {args.record}")
        return 0
    except Refused as reason:
        print(f"refused: {reason}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
