#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["PyYAML>=6.0", "jsonschema>=4.18"]
# ///
"""Decide a package's gate from its inspection record (D22).

  gate.py --package WORK_PACKAGE --record INSPECTION_RECORD

Each done-means check is an inspection point: hold, witness or review,
carried out by code, a person or both. The gate is green only when every
check has a recorded point of the same type that:

  passed,
  is signed, if it is a hold point,
  had the notice the plan requires, if it is a witness point.

Prints the red points and exits 1 if any; exits 0 when green.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from common import ContractError, load_contract, run


def red_points(package: dict, record: dict) -> list[str]:
    if record["package"] != package["id"]:
        raise ContractError(f"the record is for package {record['package']}, not {package['id']}")
    recorded = {point["check"]: point for point in record["points"]}
    red = []
    for check in package["done_means"]:
        point = recorded.get(check["id"])
        if point is None:
            red.append(f"{check['id']}: no result recorded")
        elif point["point"] != check["point"] or point["by"] != check["by"]:
            red.append(f"{check['id']}: recorded as a {point['point']} point by {point['by']}, planned as {check['point']} by {check['by']}")
        elif point["result"] != "pass":
            red.append(f"{check['id']}: failed ({point['evidence']})")
        elif point["point"] == "hold" and not point.get("signed_by"):
            red.append(f"{check['id']}: hold point not signed")
        elif point["point"] == "witness" and not point.get("notice_given"):
            red.append(f"{check['id']}: witness point carried out without notice")
    planned = {check["id"] for check in package["done_means"]}
    red += [f"{check}: recorded but not in the package" for check in sorted(set(recorded) - planned)]
    return red


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--package", type=Path, required=True)
    parser.add_argument("--record", type=Path, required=True, help="the package's inspection record")
    args = parser.parse_args()

    package = load_contract(args.package, "work-package")
    record = load_contract(args.record, "inspection-record")
    red = red_points(package, record)
    for line in red:
        sys.stdout.write(f"red: {line}\n")
    sys.stdout.write("gate: red\n" if red else "gate: green\n")
    return 1 if red else 0


if __name__ == "__main__":
    run(main)
