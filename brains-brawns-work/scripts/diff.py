#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["PyYAML>=6.0", "jsonschema>=4.18"]
# ///
"""Diff the author's and the blind reviewer's product breakdowns (D12).

  diff.py --author PBS --reviewer PBS --needs NEED_REGISTER [--out FILE]

A traced pair is the author's and the reviewer's nodes that cite the same
need. Names differ between two independent plans, so a pair is compared by
what can be checked: the product types and channels of its leaves. Reports:

  traced_pairs   each need both sides cite, with any differences
  author_only    needs only the author cites
  reviewer_only  needs only the reviewer cites (the author likely missed them)
  uncited        confirmed needs neither cites, and citations of needs that
                 aren't confirmed

Exits 1 unless every list is empty and no pair differs ("resolved").
"""

from __future__ import annotations

import argparse
from pathlib import Path

from common import check, load_contract, run, write_json


def leaf_ids(pbs: dict) -> set[str]:
    parents = {node.get("parent") for node in pbs["nodes"]}
    return {node["id"] for node in pbs["nodes"] if node["id"] not in parents}


def by_need(pbs: dict) -> dict[str, list[dict]]:
    cited: dict[str, list[dict]] = {}
    for node in pbs["nodes"]:
        for need in node["cites"]:
            cited.setdefault(need, []).append(node)
    return cited


def shape(nodes: list[dict], leaves: set[str]) -> tuple[set[str], set[str]]:
    """The product types and explicit channels of a pair side's leaves."""
    leaf_nodes = [node for node in nodes if node["id"] in leaves]
    types = {node["type"] for node in leaf_nodes if "type" in node}
    channels = {channel for node in leaf_nodes for channel in node.get("channels", [])}
    return types, channels


def differences(author: tuple[set[str], set[str]], reviewer: tuple[set[str], set[str]]) -> list[str]:
    found = []
    for label, mine, theirs in (("types", author[0], reviewer[0]), ("channels", author[1], reviewer[1])):
        if theirs - mine:
            found.append(f"reviewer has {label} the author lacks: {', '.join(sorted(theirs - mine))}")
        if mine - theirs:
            found.append(f"author has {label} the reviewer lacks: {', '.join(sorted(mine - theirs))}")
    return found


def diff(author: dict, reviewer: dict, register: dict, author_path: str, reviewer_path: str) -> dict:
    confirmed = {need["id"] for need in register["needs"] if need["status"] == "confirmed"}
    author_needs, reviewer_needs = by_need(author), by_need(reviewer)
    author_leaves, reviewer_leaves = leaf_ids(author), leaf_ids(reviewer)

    pairs = []
    for need in sorted(set(author_needs) & set(reviewer_needs)):
        mine, theirs = author_needs[need], reviewer_needs[need]
        pairs.append({
            "need": need,
            "author": [node["id"] for node in mine],
            "reviewer": [node["id"] for node in theirs],
            "differences": differences(shape(mine, author_leaves), shape(theirs, reviewer_leaves)),
        })

    uncited = [f"{need} (confirmed, cited by neither)" for need in sorted(confirmed - set(author_needs) - set(reviewer_needs))]
    for side, needs in (("author", author_needs), ("reviewer", reviewer_needs)):
        for need in sorted(set(needs) - confirmed):
            nodes = ", ".join(node["id"] for node in needs[need])
            uncited.append(f"{need} (not a confirmed need) cited by the {side}'s {nodes}")

    result = {
        "author_pbs": author_path,
        "reviewer_pbs": reviewer_path,
        "traced_pairs": pairs,
        "author_only": sorted(set(author_needs) - set(reviewer_needs)),
        "reviewer_only": sorted(set(reviewer_needs) - set(author_needs)),
        "uncited": uncited,
    }
    gaps = result["author_only"] or result["reviewer_only"] or uncited or any(pair["differences"] for pair in pairs)
    result["result"] = "gaps" if gaps else "resolved"
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--author", type=Path, required=True)
    parser.add_argument("--reviewer", type=Path, required=True)
    parser.add_argument("--needs", type=Path, required=True, help="the need register")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()

    author = load_contract(args.author, "product-breakdown")
    reviewer = load_contract(args.reviewer, "product-breakdown")
    register = load_contract(args.needs, "need-register")
    result = diff(author, reviewer, register, str(args.author), str(args.reviewer))
    check(result, "model-diff", "model diff")
    write_json(result, args.out)
    return 0 if result["result"] == "resolved" else 1


if __name__ == "__main__":
    run(main)
