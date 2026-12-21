# /// script
# requires-python = ">=3.9"
# dependencies = ["pyyaml"]
# ///
"""Check a spec-architect spec against the skill's final checks.

Usage: python scripts/check_spec.py SPEC.md   (or: uv run scripts/check_spec.py SPEC.md)

Prints each failed check with a detail, then "N/M checks passed".
Exits 0 when every check passes, 1 otherwise. Renders each Mermaid diagram
with mermaid-cli (mmdc) when it is installed; skips rendering otherwise.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is missing: pip install pyyaml (or run with uv run)")

STATUSES = {"not-started", "in-progress", "paused", "done", "benched"}
results = []


def check(name, ok, detail=""):
    results.append((ok, name, detail))


def main(path):
    text = Path(path).read_text()

    # Top properties
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    check("top properties block present", bool(m))
    props = yaml.safe_load(m.group(1)) if m else {}
    for key in ("status", "status_note", "updated", "accountable"):
        check(f"property '{key}' present", key in props)
    check("status uses allowed vocabulary", props.get("status") in STATUSES, str(props.get("status")))
    check("updated is DD/MM/YYYY", bool(re.fullmatch(r"\d{2}/\d{2}/\d{4}", str(props.get("updated", "")))),
          str(props.get("updated")))

    # Heading outline
    h2 = re.findall(r"^## (.+)$", text, re.M)
    want = ["Plan at a glance", "MVP", "Refinement", "Parked", "Reachability check"]
    positions = [next((i for i, h in enumerate(h2) if h.startswith(w)), -1) for w in want]
    check("all H2 sections present", all(p >= 0 for p in positions), str(h2))
    check("H2 sections in required order", positions == sorted(positions) and -1 not in positions)
    glance = re.search(r"^## Plan at a glance\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    size_line = re.search(r"^Size: (?!<)\S.*$", glance.group(1), re.M) if glance else None
    check("Plan at a glance states the size", bool(size_line))

    # Phase headings and their bodies
    heads = list(re.finditer(r"^### (P\d+) · (MVP|Refinement) · (Must|Should|Could) · (.+)$", text, re.M))
    all_h3 = re.findall(r"^### (.+)$", text, re.M)
    check("every H3 is a well-formed phase heading", len(heads) == len(all_h3),
          f"{len(heads)} well-formed of {len(all_h3)}")
    nums = [int(h.group(1)[1:]) for h in heads]
    check("phase numbers continuous from P1", nums == list(range(1, len(nums) + 1)), str(nums))

    phases = {}
    for i, h in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        nxt_h2 = re.search(r"^## ", text[h.end():end], re.M)
        body = text[h.end(): h.end() + nxt_h2.start()] if nxt_h2 else text[h.end():end]
        pid = h.group(1)
        ymls = re.findall(r"```yaml\n(.*?)```", body, re.S)
        docs = []
        for y in ymls:
            try:
                docs.append(yaml.safe_load(y))
            except yaml.YAMLError as e:
                mark = getattr(e, "problem_mark", None)
                line = y.splitlines()[mark.line].strip()[:90] if mark else ""
                check(f"{pid} YAML block parses", False, line)
        phase = next((d for d in docs if isinstance(d, dict) and d.get("phase") == pid), None)
        handoff = next((d for d in docs if isinstance(d, dict) and d.get("handoff") == pid), None)
        phases[pid] = dict(band=h.group(2), moscow=h.group(3), y=phase, handoff=handoff, body=body)
        check(f"{pid} has phase YAML", phase is not None)
        check(f"{pid} has '#### {pid} handoff' heading", re.search(rf"^#### {pid} handoff", body, re.M) is not None)
        check(f"{pid} has handoff YAML with SBAR fields", handoff is not None and all(
            k in handoff for k in ("situation", "background", "assessment", "recommendation", "inputs", "done_when")))
        if phase:
            check(f"{pid} heading band matches YAML", phase.get("band") == h.group(2).lower())
            check(f"{pid} heading MoSCoW matches YAML", phase.get("moscow") == h.group(3).lower())
            check(f"{pid} status valid", phase.get("status") in STATUSES)
            check(f"{pid} has responsible", bool(phase.get("responsible")))
            proof = phase.get("proof") or {}
            check(f"{pid} proof has start/drive/observe/proves",
                  all(k in proof for k in ("start", "drive", "observe", "proves")))
            if h.group(2) == "MVP":
                check(f"{pid} MVP phase is Must", h.group(3) == "Must")
            else:
                check(f"{pid} Refinement names what it thickens", bool(phase.get("thickens")))
                check(f"{pid} Refinement proof has regression line", "regression" in proof)

    # Band order: all MVP before all Refinement
    bands = [p["band"] for p in phases.values()]
    check("all MVP phases precede Refinement phases", bands == sorted(bands, key=lambda b: b != "MVP"))

    # Dependencies
    dep = {pid: set((p["y"] or {}).get("depends_on") or []) for pid, p in phases.items()}
    unb = {pid: set((p["y"] or {}).get("unblocks") or []) for pid, p in phases.items()}
    for pid in phases:
        mirrored = {o for o in phases if pid in dep[o]}
        check(f"{pid} unblocks mirrors depends_on", unb[pid] == mirrored,
              f"unblocks={sorted(unb[pid])} expected={sorted(mirrored)}")
        if phases[pid]["band"] == "MVP":
            bad = [d for d in dep[pid] if phases.get(d, {}).get("band") == "Refinement"]
            check(f"{pid} MVP depends on no Refinement phase", not bad, str(bad))
        for d in dep[pid]:
            check(f"{pid} depends only on earlier phases ({d})", d in phases and int(d[1:]) < int(pid[1:]))

    mvp = [pid for pid, p in phases.items() if p["band"] == "MVP"]
    if mvp:
        last = phases[mvp[-1]]["y"] or {}
        proof_text = str(last.get("proof", "")).lower()
        check("last MVP proof is an end-to-end run", "end-to-end" in proof_text or "end to end" in proof_text,
              mvp[-1])

    # Mermaid diagrams
    blocks = re.findall(r"```mermaid\n(.*?)```", text, re.S)
    flows = [b for b in blocks if b.lstrip().startswith("flowchart")]
    check("exactly one phase map flowchart", len(flows) == 1, str(len(flows)))
    if flows:
        fc = flows[0]
        check("phase map is top-to-bottom", fc.lstrip().startswith("flowchart TD") or fc.lstrip().startswith("flowchart TB"))
        edges = set()
        for line in fc.splitlines():
            ids = re.findall(r"\b(P\d+)\b(?:\[[^\]]*\])?", line)
            chain = re.split(r"-->|-\.->|==>", line)
            if len(chain) > 1:
                nodes = [re.search(r"\b(P\d+)\b", c) for c in chain]
                nodes = [n.group(1) for n in nodes if n]
                edges |= set(zip(nodes, nodes[1:]))
        want_edges = {(d, pid) for pid in phases for d in dep[pid]}
        check("phase map arrows == depends_on links", edges == want_edges,
              f"missing={sorted(want_edges - edges)} extra={sorted(edges - want_edges)}")
    check("journey diagram present", any(b.lstrip().startswith("journey") for b in blocks))

    acct = str(props.get("accountable", "prompter"))
    for b in blocks:
        if not b.lstrip().startswith("sequenceDiagram"):
            continue
        parts = re.findall(r"^\s*(?:participant|actor) (\S+)", b, re.M)
        arrows = re.findall(r"^\s*([\w ]+?)\s*(?:->>|-->>|--x|-x|->|-->|-\)|--\))\s*([\w ]+?)\s*:", b, re.M)
        title = re.search(r"Zoom: (P\d+)", b)
        tag = title.group(1) if title else "?"
        check(f"zoom {tag}: titled 'Zoom: P<n>'", title is not None)
        check(f"zoom {tag}: reader is first lane", bool(parts) and parts[0] == acct, str(parts[:1]))
        check(f"zoom {tag}: <=5 lanes", len(parts) <= 5, str(len(parts)))
        if arrows:
            check(f"zoom {tag}: first arrow leaves reader", arrows[0][0].strip() == acct, str(arrows[0]))
            check(f"zoom {tag}: last arrow returns to reader", arrows[-1][1].strip() == acct, str(arrows[-1]))

    # Render every diagram (only when mermaid-cli is installed)
    if shutil.which("mmdc") is None:
        print("note: mmdc not found; diagrams not rendered")
        blocks_to_render = []
    else:
        blocks_to_render = blocks
    cfg = Path(tempfile.gettempdir()) / "pp.json"
    # mmdc drives headless Chromium, which refuses to start as root without this flag
    cfg.write_text('{"args":["--no-sandbox"]}')
    for i, b in enumerate(blocks_to_render):
        src = Path(tempfile.gettempdir()) / f"spec_d{i}.mmd"
        src.write_text(b)
        r = subprocess.run(["mmdc", "-p", str(cfg), "-i", str(src), "-o", str(src.with_suffix(".svg"))],
                           capture_output=True, text=True)
        check(f"diagram {i} ({b.split()[0]}) renders", r.returncode == 0, r.stderr.strip()[:150])

    # Reachability table
    check("reachability table present",
          "| Affordance | Introduced in | Backing capability | Backing capability lands in |" in text)

    failed = [r for r in results if not r[0]]
    for ok, name, detail in results:
        if not ok:
            print(f"FAIL  {name}  {detail}")
    print(f"\n{len(results) - len(failed)}/{len(results)} checks passed")
    return 0 if not failed else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Check a spec-architect spec.")
    parser.add_argument("spec", help="path to the spec Markdown file")
    sys.exit(main(parser.parse_args().spec))
