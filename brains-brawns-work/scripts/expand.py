#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["PyYAML>=6.0", "jsonschema>=4.18"]
# ///
"""Expand a stage's products into cells: product × lifecycle step × channel (D13).

  expand.py --pbs PBS --profile PROJECT_PROFILE [--pack PACK_DIR]
            [--exception FILE ...] [--package FILE ...] [--baseline FILE]
            [--require-covered] [--out FILE]

Every leaf product gets one cell per profile row that applies to the project's
facts, per channel. A cell then takes the first status that fits:

  excepted   a Sponsor-approved cell-omission exception names it
  built      the baseline marks it built (or untraced)
  planned    a work package names it
  blank      nothing covers it: an omission

The pack is --pack if given; otherwise the project profile's pack.path
(relative to the profile), or the skill's own assets/packs/<pack.name>.

With --require-covered, exits 1 if any cell is blank (D15, D16).
A profile that leaves a generic lifecycle step neither covered nor marked
not_applicable is refused (I2).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from common import SKILL_ROOT, ContractError, check, load_contract, load_pack, run, write_json

BUNDLED_PACKS = SKILL_ROOT / "assets" / "packs"


def pack_dir(project: dict, profile_path: Path) -> Path:
    """Where the project's pack lives: its own path, or one bundled with the skill."""
    pack = project["pack"]
    if "path" in pack:
        return (profile_path.parent / pack["path"]).resolve()
    return BUNDLED_PACKS / pack["name"]


def applies(row: dict, facts: dict, source: str) -> bool:
    condition = row["applies_when"]
    if condition == "always":
        return True
    for fact, wanted in condition.items():
        if fact not in facts:
            raise ContractError(f"{source}: row {row['step']} tests fact '{fact}', which the project profile doesn't set")
        value = facts[fact]
        if (wanted not in value) if isinstance(value, list) else (value != wanted):
            return False
    return True


def approved_omissions(paths: list[Path]) -> dict[str, str]:
    """Cell id → the approved exception that removes it."""
    omitted: dict[str, str] = {}
    for path in paths:
        exception = load_contract(path, "exception")
        answer = exception.get("answer")
        if exception["trigger"] == "cell-omission" and answer and answer["decision"] == "approved":
            omitted.update({cell: exception["id"] for cell in exception.get("cells", [])})
    return omitted


def leaves(pbs: dict) -> list[dict]:
    parents = {node.get("parent") for node in pbs["nodes"]}
    return [node for node in pbs["nodes"] if node["id"] not in parents]


def expand(pbs: dict, project: dict, pack: dict, profiles: dict[str, dict]) -> list[dict]:
    cells = []
    for node in leaves(pbs):
        if node.get("type") not in profiles:
            raise ContractError(f"product {node['id']}: a leaf needs a type from the {pack['name']} pack ({', '.join(profiles)})")
        channels = node.get("channels", project["channels"])
        unknown = set(channels) - set(pack["channels"])
        if unknown:
            raise ContractError(f"product {node['id']}: channels {', '.join(sorted(unknown))} aren't in the {pack['name']} pack")
        profile = profiles[node["type"]]
        for row in profile["rows"]:
            if not applies(row, project["facts"], f"profile {node['type']}"):
                continue
            for channel in channels:
                if "channels" in row and channel not in row["channels"]:
                    continue
                cells.append({
                    "id": f"{node['id']}/{row['step']}/{channel}",
                    "product": node["id"],
                    "step": row["step"],
                    "generic": row["generic"],
                    "channel": channel,
                    "status": "blank",
                    "provenance": row["provenance"],
                    "work_package": None,
                    "exception": None,
                })
    return cells


def mark(cells: list[dict], omitted: dict[str, str], baseline: dict[str, str], packages: dict[str, str]) -> None:
    for cell in cells:
        if cell["id"] in omitted:
            cell["status"], cell["exception"] = "excepted", omitted[cell["id"]]
        elif baseline.get(cell["id"]) in ("built", "untraced"):
            cell["status"] = baseline[cell["id"]]
        elif cell["id"] in packages:
            cell["status"], cell["work_package"] = "planned", packages[cell["id"]]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pbs", type=Path, required=True)
    parser.add_argument("--profile", type=Path, required=True, help="the project's project-profile.yaml")
    parser.add_argument("--pack", type=Path, help="the pack's directory (default: from the project profile)")
    parser.add_argument("--exception", type=Path, action="append", default=[])
    parser.add_argument("--package", type=Path, action="append", default=[])
    parser.add_argument("--baseline", type=Path, help="a cells file with built and untraced cells")
    parser.add_argument("--require-covered", action="store_true")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()

    pbs = load_contract(args.pbs, "product-breakdown")
    project = load_contract(args.profile, "project-profile")
    pack, profiles = load_pack(args.pack or pack_dir(project, args.profile))
    if pack["name"] != project["pack"]["name"]:
        raise ContractError(f"{args.profile}: names pack {project['pack']['name']}, but the pack found is {pack['name']}")
    cells = expand(pbs, project, pack, profiles)

    baseline = {}
    if args.baseline:
        baseline_cells = load_contract(args.baseline, "cell")
        baseline = {cell["id"]: cell["status"] for cell in baseline_cells}
    packages = {}
    for path in args.package:
        package = load_contract(path, "work-package")
        packages.update({cell: package["id"] for cell in package["cells"]})
    omitted = approved_omissions(args.exception)
    mark(cells, omitted, baseline, packages)

    known = {cell["id"] for cell in cells}
    for cell_id in sorted((set(omitted) | set(packages)) - known):
        sys.stderr.write(f"warning: {cell_id} is named by an exception or package but isn't a cell\n")

    check(cells, "cell", "expanded cells")
    write_json(cells, args.out)
    blank = [cell["id"] for cell in cells if cell["status"] == "blank"]
    sys.stderr.write(f"{len(cells)} cells, {len(blank)} blank\n")
    if args.require_covered and blank:
        for cell_id in blank:
            sys.stderr.write(f"blank: {cell_id}\n")
        return 1
    return 0


if __name__ == "__main__":
    run(main)
