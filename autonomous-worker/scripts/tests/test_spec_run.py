"""Run from the skill folder: python3 -m unittest discover -s scripts/tests"""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(SKILL / "scripts"))
import spec_run  # noqa: E402

PHASE = """### {id} · {title}

```yaml
phase: {id}
band: {band}
status: not-started  # progress
responsible: {who}
depends_on: {needs}
```

#### {id} handoff

```yaml
handoff: {id}
situation: "not started"
background: "facts"
```

"""
TOP = """---
status: not-started
status_note: ""
updated: 01/01/2026
---
# Tea round

## Answers decided in advance

```bash
# not a heading
```

## Phases

"""


def spec_text():
    return TOP + "".join(
        PHASE.format(id=i, title=t, band=b, who=w, needs=n)
        for i, t, b, w, n in (
            ("P1", "Kettle", "mvp", "AI", "[]"),
            ("P2", "Tea", "mvp", "prompter", "\n  - P1"),
            ("P3", "Biscuits", "refinement", "AI", "[P1]  # nice to have"),
        )
    )


class SpecRunTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.spec = Path(folder.name, "spec.md")
        self.record = Path(folder.name, "run", "record.json")
        self.spec.write_text(spec_text(), encoding="utf-8")

    def call(self, *args, refused=None):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = spec_run.main([str(a) for a in args])
        if refused is None:
            self.assertEqual(code, 0, err.getvalue())
        else:
            self.assertEqual(code, 2, out.getvalue())
            self.assertIn(refused, err.getvalue())
        return out.getvalue()

    def edit_record(self, **changes):
        data = json.loads(self.record.read_text(encoding="utf-8"))
        data.update(changes)
        self.record.write_text(json.dumps(data), encoding="utf-8")

    def start(self, **changes):
        self.call("init", self.spec, self.record)
        self.edit_record(models={"brain": "strong", "brawn": "cheap"}, **changes)

    def save(self, package, *args, refused=None):
        return self.call("save", self.record, package, *args, refused=refused)

    def worker(self, package, role, refused=None):
        return self.call("worker", self.record, package, role, refused=refused)

    def finish(self, package, *more):
        """Take a package through build and inspection."""
        self.save(package, "--tests", "tests@abc")
        for role in ("builder", "inspector"):
            self.worker(package, role)
            self.save(package, "--finished", role, *more)

    def test_next_gives_only_ready_phases_and_every_limit(self):
        self.start(approved=["push the branch"])
        out = self.call("next", self.record)
        self.assertIn("READY P1", out)
        self.assertNotIn("READY P2", out)
        self.assertIn("later: P2, P3", out)
        self.assertIn("push the branch", out)

    def test_slice_is_one_section(self):
        out = self.call("slice", self.spec, "P1")
        self.assertIn("P1 handoff", out)
        self.assertNotIn("Biscuits", out)
        self.assertIn("# not a heading", self.call("slice", self.spec, "answers decided in advance"))
        self.call("slice", self.spec, "Nope", refused="## Phases")

    def test_handed_over_phase_runs_to_done_and_shows_in_the_spec(self):
        self.start(inspector_may_sign=["P1"])
        self.finish("P1")
        self.save("P1", "--status", "done", "--signed-by", "inspector", "--note", 'boils: "hot"')
        out = self.call("next", self.record)
        self.assertIn("READY P2", out)
        self.assertIn("READY P3", out)
        text = self.spec.read_text(encoding="utf-8")
        self.assertIn('situation: "boils: \\"hot\\""', text)
        self.assertTrue(text.startswith("---\nstatus: in-progress\n"))

    def test_sign_off_rules(self):
        self.start()
        self.save("P1", "--status", "done", refused="needs --signed-by")
        self.save("P1", "--status", "done", "--signed-by", "inspector", refused="hasn't handed")
        self.edit_record(inspector_may_sign=["P1", "P2"])
        self.save("P1", "--status", "done", "--signed-by", "inspector", refused="no inspector")
        self.save("P2", "--status", "done", "--signed-by", "accountable", refused="depends on P1")
        self.save("P1", "--status", "done", "--signed-by", "accountable")
        self.finish("P2")
        self.save("P2", "--status", "done", "--signed-by", "inspector", refused="end-to-end proof")

    def test_a_rebuild_needs_a_new_inspection(self):
        self.start(inspector_may_sign=["P1"])
        self.finish("P1")
        self.worker("P1", "builder")
        self.save("P1", "--finished", "builder")
        self.save("P1", "--status", "done", "--signed-by", "inspector", refused="no inspector")

    def test_worker_rules(self):
        self.call("init", self.spec, self.record)
        self.worker("P1", "designer", refused="no brain model approved")
        self.edit_record(models={"brain": "strong", "brawn": "cheap"})
        self.worker("P1", "builder", refused="no locked tests")
        self.worker("P2", "designer", refused="depends on P1")
        self.save("P1", "--tests", "tests@abc")
        for _ in range(3):
            self.worker("P1", "builder")
            self.worker("P1", "builder", refused="already started")
            self.save("P1", "--finished", "builder")
        self.worker("P1", "builder", refused="LIMIT")
        self.worker("P1", "redesigner")
        self.save("P1", "--finished", "redesigner")
        self.worker("P1", "builder")
        self.worker("P1", "redesigner", refused="LIMIT")
        self.edit_record(used={"brain": 8, "brawn": 4})
        self.worker("P1", "inspector", refused="LIMIT")

    def test_outside_action_is_not_repeated(self):
        self.start()
        self.save("P1", "--starting", "open pull request")
        self.assertEqual(self.record.read_text(encoding="utf-8").count("open pull request"), 1)
        self.save("P1", "--starting", "open pull request", refused="already pending")
        self.save("P1", "--status", "done", "--signed-by", "accountable", refused="unfinished")
        self.save("P1", "--finished", "open pull request", "--where", "branch tea")

    def test_parts_hold_their_phase_open(self):
        self.start(inspector_may_sign=["P1"])
        self.finish("P1.1")
        out = self.call("next", self.record)
        self.assertIn("RESUME P1 ", out)
        self.assertIn("part P1.1", out)
        self.save("P1", "--status", "done", "--signed-by", "accountable", refused="P1.1")
        self.save("P1.1", "--status", "done", "--signed-by", "inspector")
        self.save("P1", "--status", "done", "--signed-by", "accountable")
        self.save("P9.1", "--note", "x", refused="no package")

    def test_waiting_and_benched(self):
        self.start()
        self.save("P1", "--status", "paused", refused="needs --note")
        self.save("P1", "--status", "paused", "--step", "proof", "--note", "kit sent")
        self.assertIn("run: paused", self.call("next", self.record))
        self.save("P1", "--status", "benched", "--note", "no kettle")
        self.assertIn("BLOCKED P2", self.call("next", self.record))

    def test_a_changed_spec_stops_the_run_until_agreed(self):
        self.start()
        text = self.spec.read_text(encoding="utf-8")
        self.spec.write_text(text.replace("Biscuits", "Cake"), encoding="utf-8")
        self.call("next", self.record, refused="text changed")
        self.worker("P1", "designer", refused="text changed")
        self.call("agree", self.record)
        self.spec.write_text(self.spec.read_text(encoding="utf-8").replace("not-started  # progress", "done", 1), encoding="utf-8")
        self.call("next", self.record, refused="P1 is not-started in the record but done")
        self.assertIn("READY P2", self.call("agree", self.record))

    def test_new_phases_need_agreement(self):
        self.start()
        extra = PHASE.format(id="P4", title="Cake", band="refinement", who="AI", needs="[P1]")
        self.spec.write_text(self.spec.read_text(encoding="utf-8") + extra, encoding="utf-8")
        self.save("P1", "--note", "x", refused="new phases")
        self.assertIn("P4", self.call("agree", self.record))

    def test_a_cut_off_save_is_repaired_from_the_record(self):
        self.start()
        before = self.spec.read_bytes()
        self.save("P1", "--status", "paused", "--note", "kit sent")
        self.spec.write_bytes(before)
        self.call("next", self.record, refused="P1 is paused in the record")
        self.save("P1")
        self.assertIn("kit sent", self.call("next", self.record))

    def test_a_damaged_record_is_refused(self):
        self.record.parent.mkdir()
        for text, reason in (("{", "can't read"), ("[]", "can't read"), ("{}", "has lost"), ('{"packages": {"P1": {}}}', "step")):
            self.record.write_text(text, encoding="utf-8")
            self.call("next", self.record, refused=reason)

    def test_unreadable_specs_are_refused(self):
        good = spec_text()
        for bad, reason in (
            (good.replace("[P1]  #", "[P7]  #"), "don't exist"),
            (good.replace("[P1]  #", "soon  #"), "can't read depends_on"),
            (good.replace("depends_on: []", "depends_on: [P2]"), "circle"),
            (good.replace("phase: P3", "phase: P2"), "a second phase block"),
            (good.replace("not-started  # progress", "todo"), "status must be"),
            (good + "```yaml\n", "never closed"),
            ("# Only words\n", "no phase blocks"),
        ):
            with self.subTest(reason):
                self.spec.write_text(bad, encoding="utf-8")
                self.call("init", self.spec, self.record, refused=reason)
                self.assertFalse(self.record.exists())

    def test_refusal_changes_nothing(self):
        self.spec.write_text(spec_text().replace('situation: "not started"', "situation: |\n  long\n  story", 1), encoding="utf-8")
        self.start()
        before = self.record.read_bytes(), self.spec.read_bytes()
        self.save("P1", "--note", "x", refused="isn't on one line")
        self.assertEqual(before, (self.record.read_bytes(), self.spec.read_bytes()))

    def test_windows_line_endings_survive(self):
        self.spec.write_bytes(spec_text().replace("\n", "\r\n").encode())
        self.start()
        self.save("P1", "--note", "warming up")
        data = self.spec.read_bytes()
        self.assertEqual(data.count(b"\n"), data.count(b"\r\n"))

    def test_template_matches_the_script(self):
        template = json.loads((SKILL / "assets" / "run-record.json").read_text(encoding="utf-8"))
        expected = spec_run.new_record("spec.md", 1)
        self.assertEqual(template.keys(), expected.keys())
        self.assertEqual(template["limits"], expected["limits"])
        self.assertEqual(template["packages"]["P1"], spec_run.new_package("not-started"))


if __name__ == "__main__":
    unittest.main()
