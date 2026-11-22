"""Tests for the line's scripts. Run from the skill root:

    python3 -m unittest discover -s scripts/tests
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

SKILL_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = SKILL_ROOT / "scripts"
FIXTURES = Path(__file__).resolve().parent / "fixtures"
PACK = SKILL_ROOT / "assets" / "packs" / "software"

sys.path.insert(0, str(SCRIPTS))
from common import ContractError, check, load, load_contract  # noqa: E402


def script(name: str, *args: str | Path, root: Path = SKILL_ROOT) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(root / "scripts" / name), *map(str, args)],
        capture_output=True,
        text=True,
        check=False,
    )


def expand(*extra: str | Path, pack: Path = PACK) -> subprocess.CompletedProcess:
    return script(
        "expand.py",
        "--pbs", FIXTURES / "pbs-author.yaml",
        "--profile", FIXTURES / "project-profile.yaml",
        "--pack", pack,
        *extra,
    )


class SkillCopy(unittest.TestCase):
    """A test that edits a throwaway copy of the skill."""

    def setUp(self) -> None:
        self.copy = Path(tempfile.mkdtemp()) / "skill"
        self.addCleanup(shutil.rmtree, self.copy.parent)
        shutil.copytree(SKILL_ROOT, self.copy, ignore=shutil.ignore_patterns("__pycache__"))
        self.line = self.copy / "assets" / "line.yaml"

    def edit(self, path: Path, old: str, new: str) -> subprocess.CompletedProcess:
        """Replace old with new in path once, then run the render check on the copy."""
        text = path.read_text()
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1))
        return script("render.py", "line", "--check", root=self.copy)


class Render(SkillCopy):

    def test_the_rendered_charter_matches_the_policies(self) -> None:
        result = script("render.py", "line", "--check")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_a_hand_edited_charter_fails_the_check(self) -> None:
        charter = self.copy / "references" / "charter.md"
        charter.write_text(charter.read_text() + "\nA hand-made rule.\n")
        result = script("render.py", "line", "--check", root=self.copy)
        self.assertEqual(result.returncode, 1)
        self.assertIn("charter.md has drifted", result.stderr)

    def test_a_policy_change_without_a_render_fails_the_check(self) -> None:
        line = self.copy / "assets" / "line.yaml"
        line.write_text(line.read_text().replace("time: Stage end +2 days", "time: Stage end +3 days"))
        result = script("render.py", "line", "--check", root=self.copy)
        self.assertEqual(result.returncode, 1)

    def test_a_duty_file_that_disagrees_with_its_owner_fails_the_check(self) -> None:
        duty = self.copy / "references" / "duties" / "d22-gate.md"
        duty.write_text(duty.read_text().replace("Role: QC Inspector", "Role: Technician"))
        result = script("render.py", "line", "--check", root=self.copy)
        self.assertEqual(result.returncode, 1)
        self.assertIn("d22-gate.md: second line", result.stderr)

    def test_a_duty_needing_an_unknown_capability_fails_the_check(self) -> None:
        duty = self.copy / "references" / "duties" / "d22-gate.md"
        duty.write_text(duty.read_text().replace("capability: inspection", "capability: jenkins"))
        result = script("render.py", "line", "--check", root=self.copy)
        self.assertEqual(result.returncode, 1)
        self.assertIn("unknown capability jenkins", result.stderr)

    def test_a_truncated_policy_value_is_refused(self) -> None:
        line = self.copy / "assets" / "line.yaml"
        line.write_text(line.read_text().replace("action: Fix the check}", "action: Fix the check, again}"))
        result = script("render.py", "line", "--check", root=self.copy)
        self.assertEqual(result.returncode, 2)
        self.assertIn("breaks the line contract", result.stderr)

    def test_render_is_deterministic(self) -> None:
        script("render.py", "line", root=self.copy)
        first = (self.copy / "references" / "charter.md").read_text()
        script("render.py", "line", root=self.copy)
        self.assertEqual(first, (self.copy / "references" / "charter.md").read_text())


class Page(SkillCopy):
    """The one page for people: a picture per group, a heading per step, the decisions and every name."""

    PAGE = SKILL_ROOT / "references" / "line-map.md"

    def setUp(self) -> None:
        super().setUp()
        self.text = self.PAGE.read_text()
        self.duties = load(SKILL_ROOT / "assets" / "line.yaml")["duties"]

    def step(self, heading: str) -> str:
        """The text under a step's heading, up to the next heading."""
        parts = self.text.split(f"\n### {heading}\n", 1)
        self.assertEqual(len(parts), 2, f"no heading {heading!r}")
        return re.split(r"\n#{2,4} ", parts[1], maxsplit=1)[0]

    def number(self, duty: dict) -> int:
        return [d["id"] for d in self.duties if d["lane"] == duty["lane"]].index(duty["id"]) + 1

    def test_every_duty_has_one_step_with_its_own_heading(self) -> None:
        self.assertEqual([d["id"] for d in self.duties], [f"D{n}" for n in range(1, 38)])
        for duty in self.duties:
            with self.subTest(duty=duty["id"]):
                self.assertEqual(len(re.findall(rf" · {duty['id']}\n", self.text)), 1)
                self.assertRegex(self.step(f"Step {self.number(duty)}: {duty['plain']['name']}"), rf" · {duty['id']}\n")

    def test_the_sponsor_finds_a_stopped_step_its_decision_and_a_good_answer(self) -> None:
        answer = self.step("Step 4: Answer the questions waiting for you")
        for label in ("Project Sponsor ✋ · D32", "**You decide:** Something stopped and needs your answer", "**You get:**", "**A good answer:**", "**Then:**"):
            self.assertIn(label, answer)
        self.assertIn("[🔄 4 Answer the questions waiting for you](#step-4-answer-the-questions-waiting-for-you)", self.text.split("## Your steps", 1)[1].split("\n## ", 1)[0])

    def test_each_step_without_a_decision_says_where_the_job_goes_next(self) -> None:
        self.assertIn("**Then the job is:** Waiting to be tried out", self.step("Step 5: Review the finished job"))

    def test_where_a_job_can_be_draws_closed_statuses_as_one_box(self) -> None:
        self.assertIn('closed["Accepted and finished or Dropped"]', self.text)
        self.assertNotIn("done[", self.text)

    def test_every_link_lands_on_a_heading_github_makes(self) -> None:
        sys.path.insert(0, str(SCRIPTS))
        from people import anchor
        self.assertEqual(anchor("Step 4: Sign the project's yes/no answers"), "step-4-sign-the-projects-yesno-answers")
        headings = [anchor(h) for h in re.findall(r"^#+ (.+)$", self.text, re.M)]
        self.assertEqual(len(headings), len(set(headings)), "two headings share a link")
        links = re.findall(r"\]\(([^)]*)\)", self.text)
        self.assertTrue(links)
        for target in links:
            with self.subTest(link=target):
                self.assertIn(target.removeprefix("#"), headings)

    def test_emojis_only_mark_groups_and_the_highlighted_role(self) -> None:
        line = load(SKILL_ROOT / "assets" / "line.yaml")
        allowed = {lane["icon"] for lane in line["lanes"]} | {"✋"}
        emoji = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF][\uFE0F]?")
        self.assertEqual(set(emoji.findall(self.text)) - allowed, set())

    def test_every_name_is_listed_with_the_lines_own_name(self) -> None:
        line = load(SKILL_ROOT / "assets" / "line.yaml")
        names = self.text.split("\n## Names\n", 1)[1]
        for entry in [*line["statuses"], *line["flags"], *line["roles"].values(), *line["contracts"].values()]:
            with self.subTest(entry=entry["plain"]["name"]):
                self.assertIn(f"- **{entry['plain']['name']}** (", names)
        for duty in self.duties:
            with self.subTest(duty=duty["id"]):
                self.assertIn(f"**{duty['plain']['name']}** ({duty['id']} {duty['name']})", names)

    def test_a_picture_of_more_than_twelve_boxes_is_refused(self) -> None:
        self.line.write_text(self.line.read_text().replace("lane: item,", "lane: stage,").replace("lane: close,", "lane: stage,"))
        result = script("render.py", "line", "--check", root=self.copy)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Stage: 22 steps, more than 12", result.stderr)

    def test_a_sponsor_duty_without_a_decision_is_refused(self) -> None:
        line = load(self.line)
        del next(d for d in line["duties"] if d["id"] == "D18")["decide"]
        self.line.write_text(yaml.safe_dump(line, allow_unicode=True, sort_keys=False))
        result = script("render.py", "line", "--check", root=self.copy)
        self.assertEqual(result.returncode, 1)
        self.assertIn("duty D18: Project Sponsor decides here, so it needs a decision", result.stderr)

    def test_a_decision_naming_a_field_is_refused(self) -> None:
        result = self.edit(self.line, "One answer per question, as short", "One has_children answer per question, as short")
        self.assertEqual(result.returncode, 1)
        self.assertIn("duty D32 decision: plain text names a field name", result.stderr)


class TalkingToPeople(SkillCopy):
    """The rules for messages to people, with a where-line per step that opens when tapped."""

    RULES = SKILL_ROOT / "references" / "talking-to-people.md"

    def test_every_step_has_a_where_line_that_opens_its_heading(self) -> None:
        sys.path.insert(0, str(SCRIPTS))
        from people import anchor
        line = load(SKILL_ROOT / "assets" / "line.yaml")
        page = (SKILL_ROOT / "references" / "line-map.md").read_text()
        headings = {anchor(h) for h in re.findall(r"^#+ (.+)$", page, re.M)}
        rules = self.RULES.read_text()
        url = f"{line['links']['base']}/references/line-map.md#"
        for duty in line["duties"]:
            with self.subTest(duty=duty["id"]):
                found = re.search(rf"^- {duty['id']}: \[(.+?)\]\({re.escape(url)}([\w-]+)\)$", rules, re.M)
                self.assertIsNotNone(found)
                self.assertIn(f"'{duty['plain']['name']}'", found.group(1))
                self.assertIn(found.group(2), headings)

    def test_every_link_is_a_full_url(self) -> None:
        links = re.findall(r"\]\(([^)]+)\)", self.RULES.read_text())
        self.assertTrue(links)
        for target in links:
            with self.subTest(link=target):
                self.assertTrue(target.startswith("https://"))

    def test_skill_md_loads_the_rules_before_writing_to_a_person(self) -> None:
        skill = (SKILL_ROOT / "SKILL.md").read_text()
        self.assertIn("load [talking-to-people.md](references/talking-to-people.md)", skill)

    def test_a_where_line_for_an_unknown_step_is_refused(self) -> None:
        result = self.edit(self.copy / "assets" / "templates" / "talking-to-people.md", "{{where:D32}}", "{{where:D99}}")
        self.assertEqual(result.returncode, 1)
        self.assertIn("a where-line for D99, which isn't a duty", result.stderr)


class Glossary(SkillCopy):
    """Plain names and questions for people, refused when they name the line's own words."""

    def test_a_duty_without_its_plain_name_is_refused_by_name(self) -> None:
        result = self.edit(self.line, ',\n     plain: {name: "Run the job\'s required checks"', ',\n     unplain: {name: "x"')
        self.assertEqual(result.returncode, 2)
        self.assertIn("(D22)", result.stderr)

    def test_a_contract_missing_from_the_line_is_refused(self) -> None:
        result = self.edit(self.line, "  adr: {file:", "  not-adr: {file:")
        self.assertEqual(result.returncode, 1)
        self.assertIn("contract adr: missing", result.stderr)

    def test_plain_text_naming_a_duty_id_path_or_field_is_refused(self) -> None:
        for old, new, what in (
            ("before anyone starts it.", "before D19 runs.", "a duty ID"),
            ("before anyone starts it.", "before readiness.yaml is written.", "a file path"),
            ("before anyone starts it.", "before has_children is set.", "a field name"),
            ("before anyone starts it.", "before it reaches ready-check.", "the line's ID"),
        ):
            with self.subTest(what=what):
                result = self.edit(self.line, old, new)
                self.assertEqual(result.returncode, 1)
                self.assertIn("duty D15: plain text names " + what, result.stderr)
                self.line.write_text((SKILL_ROOT / "assets" / "line.yaml").read_text())

    def test_a_pack_fact_without_a_plain_question_is_refused(self) -> None:
        pack = self.copy / "assets" / "packs" / "software" / "pack.yaml"
        result = self.edit(pack, "  - {id: has_children, question: \"Do some records belong to other records?\"}\n", "")
        self.assertEqual(result.returncode, 2)
        self.assertIn("no plain question for has_children, which profile rows test", result.stderr)

    def test_a_pack_outside_the_skill_without_a_plain_question_is_refused(self) -> None:
        pack = self.copy / "assets" / "packs" / "software"
        (pack / "pack.yaml").write_text((pack / "pack.yaml").read_text().replace(
            "  - {id: has_retention, question: \"Must old log entries be deleted after a set time?\"}\n", ""))
        result = expand(pack=pack)
        self.assertEqual(result.returncode, 2)
        self.assertIn("no plain question for has_retention", result.stderr)

    def test_a_pack_question_naming_a_field_is_refused(self) -> None:
        pack = self.copy / "assets" / "packs" / "software" / "pack.yaml"
        result = self.edit(pack, "Do some records belong to other records?", "Is has_children set?")
        self.assertEqual(result.returncode, 2)
        self.assertIn("plain text names a field name", result.stderr)

    def test_a_pack_with_no_facts_is_refused(self) -> None:
        pack = self.copy / "assets" / "packs" / "renovation" / "pack.yaml"
        result = self.edit(pack, "facts:\n  - {id: replacing_existing, question: \"Is an existing kitchen being taken out?\"}\n", "")
        self.assertEqual(result.returncode, 2)
        self.assertIn("'facts' is a required property", result.stderr)


class Expand(unittest.TestCase):
    def cells(self, result: subprocess.CompletedProcess) -> dict[str, dict]:
        return {cell["id"]: cell for cell in json.loads(result.stdout)}

    def test_a_seeded_omission_shows_as_a_blank_cell(self) -> None:
        result = expand(
            "--package", FIXTURES / "package-note.yaml",
            "--package", FIXTURES / "package-tag.yaml",
            "--exception", FIXTURES / "exception-approved.yaml",
            "--require-covered",
        )
        self.assertEqual(result.returncode, 1)
        blank = [cell_id for cell_id, cell in self.cells(result).items() if cell["status"] == "blank"]
        self.assertEqual(blank, ["P-1/undo/web"])
        self.assertIn("blank: P-1/undo/web", result.stderr)

    def test_rows_whose_facts_dont_hold_make_no_cells(self) -> None:
        cells = self.cells(expand())
        self.assertNotIn("P-1/migrate-on-shape-change/web", cells)
        self.assertNotIn("P-1/child-delete-rule/web", cells)
        self.assertIn("P-1/undo/web", cells)

    def test_only_an_approved_exception_removes_a_cell(self) -> None:
        approved = self.cells(expand("--exception", FIXTURES / "exception-approved.yaml"))
        self.assertEqual(approved["P-2/end-of-either-side/web"]["status"], "excepted")
        self.assertEqual(approved["P-2/end-of-either-side/web"]["exception"], "X-1")
        unanswered = self.cells(expand("--exception", FIXTURES / "exception-unanswered.yaml"))
        self.assertEqual(unanswered["P-2/end-of-either-side/web"]["status"], "blank")

    def test_a_profile_missing_a_lifecycle_step_is_refused(self) -> None:
        pack = Path(tempfile.mkdtemp()) / "software"
        self.addCleanup(shutil.rmtree, pack.parent)
        shutil.copytree(PACK, pack)
        profile = pack / "profiles" / "link.yaml"
        profile.write_text(profile.read_text().replace("  - {step: permission-state", "  - {step: nope, generic: use, applies_when: always, provenance: test, last_triggered: null}\n  #"))
        result = expand(pack=pack)
        self.assertEqual(result.returncode, 2)
        self.assertIn("denied (I2)", result.stderr)

    def test_a_row_testing_an_unset_fact_is_refused(self) -> None:
        profile = Path(tempfile.mkdtemp()) / "project-profile.yaml"
        self.addCleanup(shutil.rmtree, profile.parent)
        profile.write_text((FIXTURES / "project-profile.yaml").read_text().replace("shape_changes: false, ", ""))
        result = script("expand.py", "--pbs", FIXTURES / "pbs-author.yaml", "--profile", profile, "--pack", PACK)
        self.assertEqual(result.returncode, 2)
        self.assertIn("'shape_changes'", result.stderr)


class Diff(unittest.TestCase):
    def diff(self, reviewer: str) -> subprocess.CompletedProcess:
        return script(
            "diff.py",
            "--author", FIXTURES / "pbs-author.yaml",
            "--reviewer", FIXTURES / reviewer,
            "--needs", FIXTURES / "needs.yaml",
        )

    def test_a_need_only_the_blind_reviewer_covers_is_a_gap(self) -> None:
        result = self.diff("pbs-reviewer.yaml")
        self.assertEqual(result.returncode, 1)
        report = json.loads(result.stdout)
        self.assertEqual(report["reviewer_only"], ["N-3"])
        self.assertEqual(report["author_only"], [])
        self.assertEqual(report["result"], "gaps")
        self.assertTrue(all(not pair["differences"] for pair in report["traced_pairs"]))

    def test_a_pair_with_different_product_types_differs(self) -> None:
        reviewer = Path(tempfile.mkdtemp()) / "pbs.yaml"
        self.addCleanup(shutil.rmtree, reviewer.parent)
        reviewer.write_text((FIXTURES / "pbs-reviewer.yaml").read_text().replace("type: link", "type: reference"))
        result = script("diff.py", "--author", FIXTURES / "pbs-author.yaml", "--reviewer", reviewer, "--needs", FIXTURES / "needs.yaml")
        pair = next(p for p in json.loads(result.stdout)["traced_pairs"] if p["need"] == "N-2")
        self.assertIn("reviewer has types the author lacks: reference", pair["differences"])

    def test_identical_plans_resolve(self) -> None:
        result = script(
            "diff.py",
            "--author", FIXTURES / "pbs-reviewer.yaml",
            "--reviewer", FIXTURES / "pbs-reviewer.yaml",
            "--needs", FIXTURES / "needs.yaml",
        )
        self.assertEqual(result.returncode, 0, result.stdout)


class Meter(unittest.TestCase):
    def test_metrics_count_only_defects_and_escapes(self) -> None:
        result = script("meter.py", "--items", FIXTURES / "items.yaml", "--quality", FIXTURES / "quality.yaml")
        self.assertEqual(result.returncode, 0, result.stderr)
        metrics = json.loads(result.stdout)["metrics"]
        self.assertEqual(metrics["first_pass_yield"], {"Plan": 0.5, "Do": 0.75, "Check": 1.0, "Try": 1.0})
        self.assertEqual(metrics["containment"], {"Plan": 0.0, "Do": None, "Check": 1.0, "Try": None})
        self.assertEqual(metrics["qualifier_mix"], {"Incorrect": 1, "Missing": 2})
        self.assertEqual(metrics["escapes_per_accepted_item"], 0.5)
        self.assertEqual(metrics["holder_miss_rate"], {"technician-a": 1, "project-manager-a": 2})
        self.assertIsNone(metrics["cell_coverage"])


class NonDigital(unittest.TestCase):
    """The core runs a project with no digital deliverables, unchanged."""

    def test_a_renovation_mandate_and_package_need_no_tokens(self) -> None:
        mandate = load_contract(FIXTURES / "renovation-mandate.yaml", "mandate")
        package = load_contract(FIXTURES / "renovation-package.yaml", "work-package")
        self.assertEqual(mandate["stage_budget"]["cost"]["unit"], "GBP")
        self.assertEqual(package["projected_cost"]["unit"], "hours")

    def test_the_scaffold_types_expand_on_their_own_channels(self) -> None:
        out = Path(tempfile.mkdtemp()) / "cells.json"
        self.addCleanup(shutil.rmtree, out.parent)
        result = script(
            "expand.py",
            "--pbs", FIXTURES / "pbs-scaffolds.yaml",
            "--profile", FIXTURES / "project-profile.yaml",
            "--pack", PACK,
            "--out", out,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        cells = {cell["id"] for cell in json.loads(out.read_text())}
        self.assertIn("S-1/story-per-state/web", cells)
        self.assertIn("S-2/upgrade-keeps-data/host", cells)
        self.assertIn("S-3/red-main-stops-work/repo", cells)
        self.assertEqual(len(cells), 25)

    def test_a_renovation_pack_expands_with_no_core_change(self) -> None:
        result = script(
            "expand.py",
            "--pbs", FIXTURES / "renovation-pbs.yaml",
            "--profile", FIXTURES / "renovation-profile.yaml",
            "--pack", SKILL_ROOT / "assets" / "packs" / "renovation",
            "--package", FIXTURES / "renovation-package.yaml",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        cells = {cell["id"]: cell for cell in json.loads(result.stdout)}
        self.assertEqual(cells["K-2/connect-and-test/on-site"]["status"], "planned")
        self.assertIn("K-1/install/handover-pack", cells)
        self.assertNotIn("K-1/dispose-of-old-kitchen/on-site", cells)
        self.assertNotIn("K-2/connect-and-test/handover-pack", cells)


class Gate(unittest.TestCase):
    def gate(self, record: str) -> subprocess.CompletedProcess:
        return script("gate.py", "--package", FIXTURES / "renovation-package.yaml", "--record", FIXTURES / record)

    def test_a_gate_of_person_signed_points_only_can_go_green(self) -> None:
        result = self.gate("renovation-inspection-green.yaml")
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("gate: green", result.stdout)

    def test_an_unsigned_hold_point_is_red(self) -> None:
        result = self.gate("renovation-inspection-unsigned.yaml")
        self.assertEqual(result.returncode, 1)
        self.assertIn("DM2: hold point not signed", result.stdout)

    def test_a_witness_point_without_notice_is_red(self) -> None:
        result = self.gate("renovation-inspection-no-notice.yaml")
        self.assertEqual(result.returncode, 1)
        self.assertIn("DM3: witness point carried out without notice", result.stdout)

    def test_a_missing_point_is_red(self) -> None:
        record = load(FIXTURES / "renovation-inspection-green.yaml")
        record["points"] = record["points"][:2]
        path = Path(tempfile.mkdtemp()) / "record.json"
        self.addCleanup(shutil.rmtree, path.parent)
        path.write_text(json.dumps(record))
        result = script("gate.py", "--package", FIXTURES / "renovation-package.yaml", "--record", path)
        self.assertEqual(result.returncode, 1)
        self.assertIn("DM3: no result recorded", result.stdout)


class Contracts(unittest.TestCase):
    def test_every_capability_meets_the_capability_contract(self) -> None:
        for path in [*SKILL_ROOT.glob("assets/capabilities/*.yaml"), *SKILL_ROOT.glob("assets/packs/*/capabilities/*.yaml")]:
            with self.subTest(path=path.name):
                load_contract(path, "capability")

    def test_every_pack_and_profile_meets_its_contract(self) -> None:
        for pack in SKILL_ROOT.glob("assets/packs/*/pack.yaml"):
            for product_type in load_contract(pack, "pack")["product_types"]:
                with self.subTest(profile=product_type["profile"]):
                    load_contract(pack.parent / product_type["profile"], "profile")

    def test_a_misspelt_pack_key_is_refused(self) -> None:
        pack = load(PACK / "pack.yaml")
        pack["inspection_polcy"] = pack.pop("inspection_policy")
        path = Path(tempfile.mkdtemp()) / "pack.yaml"
        self.addCleanup(shutil.rmtree, path.parent)
        path.write_text(json.dumps(pack))
        with self.assertRaisesRegex(ContractError, "inspection_polcy"):
            load_contract(path, "pack")

    def test_a_tenth_learned_row_is_refused(self) -> None:
        profile = load(PACK / "profiles" / "owned-record.yaml")
        learned = {"generic": "use", "applies_when": "always", "provenance": "escape E-1", "last_triggered": None, "learned": True}
        profile["rows"] += [{**learned, "step": f"learned-{n}"} for n in range(10)]
        path = Path(tempfile.mkdtemp()) / "profile.yaml"
        self.addCleanup(shutil.rmtree, path.parent)
        path.write_text(json.dumps(profile))
        with self.assertRaises(ContractError):
            load_contract(path, "profile")


class CompetenceRegister(unittest.TestCase):
    """Who holds each role, and the communication plan: how each holder reads and where to reach them."""

    def refusal(self, holder: str, change) -> str:
        """The error a fresh copy of the sample register gives once change has edited the named holder."""
        register = load(FIXTURES / "competence.yaml")
        change(next(entry for entry in register["holders"] if entry["id"] == holder))
        with self.assertRaises(ContractError) as refused:
            check(register, "competence-register", "competence.yaml")
        return str(refused.exception)

    def test_a_register_with_a_plan_for_every_holder_passes(self) -> None:
        load_contract(FIXTURES / "competence.yaml", "competence-register")

    def test_a_holder_missing_kind_reads_or_channel_is_refused_by_name(self) -> None:
        for field in ("kind", "reads", "channel"):
            with self.subTest(field=field):
                error = self.refusal("owner", lambda holder: holder.pop(field))
                self.assertIn("(owner)", error)
                self.assertIn(f"'{field}' is a required property", error)

    def test_an_other_channel_without_its_name_is_refused(self) -> None:
        self.assertIn("'channel_name' is a required property", self.refusal("tester", lambda holder: holder.pop("channel_name")))

    def test_an_agent_without_its_model_family_or_eval_is_refused(self) -> None:
        changes = {
            "model": lambda holder: holder.pop("model"),
            "family": lambda holder: holder.pop("family"),
            "eval": lambda holder: holder["roles"][0].pop("eval"),
        }
        for field, change in changes.items():
            with self.subTest(field=field):
                self.assertIn(f"'{field}' is a required property", self.refusal("technician-a", change))

    def test_a_person_without_evidence_is_refused(self) -> None:
        self.assertIn("'evidence' is a required property", self.refusal("owner", lambda holder: holder["roles"][0].pop("evidence")))

    def test_an_unknown_way_of_reading_is_refused(self) -> None:
        self.assertIn("'simple' is not one of", self.refusal("owner", lambda holder: holder.update(reads="simple")))


class Shareable(unittest.TestCase):
    """The skill meets the Agent Skills specification and works for anyone."""

    def frontmatter(self) -> dict:
        text = (SKILL_ROOT / "SKILL.md").read_text()
        self.assertTrue(text.startswith("---\n"))
        return yaml.safe_load(text.split("---\n", 2)[1])

    def test_skill_md_meets_the_agent_skills_specification(self) -> None:
        meta = self.frontmatter()
        self.assertLessEqual(set(meta), {"name", "description", "license", "compatibility", "metadata", "allowed-tools"})
        name = meta["name"]
        self.assertRegex(name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
        self.assertLessEqual(len(name), 64)
        self.assertEqual(name, SKILL_ROOT.name)
        self.assertTrue(1 <= len(meta["description"]) <= 1024)
        self.assertTrue(1 <= len(meta["compatibility"]) <= 500)
        self.assertTrue(all(isinstance(k, str) and isinstance(v, str) for k, v in meta["metadata"].items()))
        self.assertLess(len((SKILL_ROOT / "SKILL.md").read_text().splitlines()), 500)

    def test_the_licence_is_bundled(self) -> None:
        self.assertEqual(self.frontmatter()["license"], "Apache-2.0")
        self.assertIn("Apache License", (SKILL_ROOT / "LICENSE").read_text())

    def test_the_skill_version_matches_the_line_version(self) -> None:
        self.assertEqual(self.frontmatter()["metadata"]["version"], load(SKILL_ROOT / "assets" / "line.yaml")["version"])

    def test_no_file_calls_a_skill_only_its_author_has(self) -> None:
        private = re.compile(r"/(thermo-nuclear-code-quality-review|design-reviewer|frontend-design|api-design-principles|review-api-design|mcp-builder|prior-art-sweep)\b")
        for path in SKILL_ROOT.rglob("*"):
            if path.is_file() and path.suffix in {".md", ".yaml", ".json", ".py"} and path != Path(__file__):
                with self.subTest(path=str(path.relative_to(SKILL_ROOT))):
                    self.assertIsNone(private.search(path.read_text()))

    def test_a_pack_outside_the_skill_expands_from_the_profile(self) -> None:
        project = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, project)
        shutil.copytree(PACK, project / "my-packs" / "software")
        profile = load(FIXTURES / "project-profile.yaml")
        profile["pack"]["path"] = "my-packs/software"
        (project / "project-profile.yaml").write_text(json.dumps(profile))
        result = script("expand.py", "--pbs", FIXTURES / "pbs-author.yaml", "--profile", project / "project-profile.yaml")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("P-1/undo/web", {cell["id"] for cell in json.loads(result.stdout)})

    def test_a_profile_naming_another_pack_is_refused(self) -> None:
        result = script("expand.py", "--pbs", FIXTURES / "pbs-author.yaml", "--profile", FIXTURES / "project-profile.yaml",
                        "--pack", SKILL_ROOT / "assets" / "packs" / "renovation")
        self.assertEqual(result.returncode, 2)
        self.assertIn("names pack software", result.stderr)


if __name__ == "__main__":
    unittest.main()
