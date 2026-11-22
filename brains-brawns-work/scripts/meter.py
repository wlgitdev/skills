#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["PyYAML>=6.0", "jsonschema>=4.18"]
# ///
"""Compute a stage's metrics from the record (D16, D36).

  meter.py --items ITEM_HISTORY --quality QUALITY_REGISTER [--cells CELLS] [--out FILE]

Counts only defects and escapes: a backlog item or a dropped finding is not
a miss. A metric with nothing to count is null ("not recorded"), never zero.

  first_pass_yield[S]   share of items that entered S with no defect or escape originating in S
  containment[S]        share of misses S should have caught that it did catch
  qualifier_mix         misses per qualifier (Missing, Incorrect, Extraneous)
  cause_mix             misses per cause class
  escapes_per_accepted_item
  cell_coverage         share of cells that aren't blank
  holder_miss_rate      misses per holder that originated them
"""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path

from common import load_contract, run, write_json

STATIONS = ("Plan", "Do", "Check", "Try")
MISSES = ("defect", "escape")


def share(part: int, whole: int) -> float | None:
    return round(part / whole, 3) if whole else None


def meter(history: dict, findings: list[dict], cells: list[dict] | None) -> dict:
    misses = [finding for finding in findings if finding["classification"] in MISSES]
    missed_items = {station: {m["item"] for m in misses if m["origin"] == station} for station in STATIONS}

    first_pass_yield = {}
    for station in STATIONS:
        entered = {item["id"] for item in history["items"] if station in item["entered"]}
        first_pass_yield[station] = share(len(entered - missed_items[station]), len(entered))

    containment = {}
    for station in STATIONS:
        owed = [m for m in misses if m["should_catch"] == station]
        containment[station] = share(sum(1 for m in owed if m["found_at"] == station), len(owed))

    accepted = sum(1 for item in history["items"] if item["status"] == "done")
    escapes = sum(1 for m in misses if m["classification"] == "escape")
    return {
        "first_pass_yield": first_pass_yield,
        "containment": containment,
        "qualifier_mix": dict(Counter(m["qualifier"] for m in misses)),
        "cause_mix": dict(Counter(m["cause_class"] for m in misses)),
        "escapes_per_accepted_item": share(escapes, accepted),
        "cell_coverage": None if cells is None else share(sum(1 for c in cells if c["status"] != "blank"), len(cells)),
        "holder_miss_rate": dict(Counter(m["holder"] for m in misses)),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--items", type=Path, required=True, help="an item-history export")
    parser.add_argument("--quality", type=Path, required=True, help="registers/quality.yaml")
    parser.add_argument("--cells", type=Path, help="the stage's cells, from expand.py")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()

    history = load_contract(args.items, "item-history")
    findings = load_contract(args.quality, "quality-register")["findings"]
    cells = load_contract(args.cells, "cell") if args.cells else None
    metrics = meter(history, findings, cells)
    write_json({"stage": history["stage"], "metrics": metrics}, args.out)
    return 0


if __name__ == "__main__":
    run(main)
