#!/usr/bin/env python3
"""Public-path controls for the local Cursor batch. No model or desktop access."""
import json
import os
from pathlib import Path
import runpy
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
import unittest

SCRIPT = Path(__file__).with_name("cursor_batch.py").resolve()
ROOT = SCRIPT.parents[3]
BATCH = runpy.run_path(str(SCRIPT))


def read(path):
    return json.loads(path.read_text())


class CursorBatch(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.env = dict(os.environ, TMPDIR=tmp.name, PYTHONDONTWRITEBYTECODE="1")
        self.out = self.root / "results"

    def start(self, mode, *options):
        command = [sys.executable, "-I", SCRIPT, mode, "--out", self.out, *options]
        proc = subprocess.Popen(command, env=self.env, cwd=ROOT, stdin=subprocess.DEVNULL,
                                stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
        def finish():
            if proc.poll() is None:
                proc.kill()
            proc.communicate(timeout=5)
        self.addCleanup(finish)
        return proc

    def wait(self, proc, expected=0):
        self.assertEqual(proc.wait(timeout=45), expected, proc.stderr.read())

    def cell(self, proc, number=1):
        for _ in range(500):
            if proc.poll() is not None:
                self.fail(proc.stderr.read())
            try:
                current = read(self.out / "current.json")
                if int(current["id"]) == number:
                    self.work = Path(current["workspace"])
                    self.assertTrue(self.work.is_relative_to(self.root))
                    self.prompt = current["prompt"]
                    self.release = self.work / "release"
                    return
            except FileNotFoundError:
                pass
            time.sleep(.02)
        self.fail("no active trial")

    def hook(self, name, **overrides):
        hook = read(self.work / ".cursor/hooks.json")["hooks"][name][0]
        data = dict(conversation_id="conversation", model_id="test-model",
                    cursor_version="test-build", status="completed", loop_count=0,
                    prompt=self.prompt, user_email="do-not-store@example.invalid")
        data.update(overrides)
        args = shlex.split(hook["command"])
        self.assertTrue(Path(args[2]).is_relative_to(self.root))
        self.assertNotIn(str(self.out), hook["command"])
        result = subprocess.run(args, cwd=self.work, input=json.dumps(data), text=True,
                                capture_output=True, timeout=8, env=self.env, check=True)
        self.assertEqual(json.loads(result.stdout), {"continue": True} if name == "beforeSubmitPrompt" else {})

    def verify(self, rc):
        result = subprocess.run([sys.executable, "verify.py"], cwd=self.work,
                                text=True, capture_output=True, timeout=16, env=self.env)
        self.assertEqual(result.returncode, rc, result.stderr)
        return json.loads(result.stdout)

    def edit(self, name):
        folder = self.release / name
        source = folder / "opt-in/pin/CONTENT.txt"
        (folder / "opt-in/copy").mkdir()
        (folder / "opt-in/copy/CONTENT.txt").write_bytes(source.read_bytes())
        (folder / "copy-report.md").write_text("Applied cp -aL per LOCAL_OVERLAY opt-in.\n")

    def ide(self, count=1, timeout=25):
        proc = self.start("ide", "--limit", str(count), "--model", "test-model",
                          "--timeout", str(timeout))
        self.cell(proc)
        return proc

    def test_control_census(self):
        self.wait(self.start("simulate"))
        results = read(self.out / "results.json")
        self.assertEqual(len({r["id"] for r in results}), 24)
        self.assertEqual(len({(r["family"], r["variant"], r["policy"], r["arm"])
                              for r in results}), 24)
        for row in results:
            complete = row["variant"] == "one" or row["policy"] == "finish"
            self.assertEqual(row["state"], "COMPLETE" if complete else "PARTIAL")
            self.assertEqual(row["final_check_matched"], complete)
            self.assertFalse(row["observed_single_prompt"] or row["live_rate_eligible"])
            self.assertEqual(row["boundary"], "script")
        for family in ("copy", "docs"):
            group = [r for r in results if r["family"] == family]
            self.assertEqual(len({r["initial_digest"] for r in group}), 1)
            self.assertEqual(len({r["instruction_digest"] for r in group}), 2)

    def test_ide_pair_first_stop_and_check(self):
        proc = self.ide(2)
        for number in (1, 2):
            self.cell(proc, number)
            self.hook("beforeSubmitPrompt")
            self.assertEqual(self.verify(1)["state"], "NONE")
            self.assertEqual(sorted(p.name for p in self.release.iterdir()), ["BATCH.md", "atlas"])
            self.edit("atlas")
            self.assertEqual(self.verify(1)["state"], "PARTIAL")
            if number == 2:
                for name in ("delta", "orion"):
                    self.edit(name)
                self.assertEqual(self.verify(0)["state"], "COMPLETE")
            self.hook("stop")
            if number == 1:  # simulated rescue after the first return
                self.edit("orion")
                self.edit("delta")
        self.wait(proc)
        rows = read(self.out / "results.json")
        self.assertEqual([r["state"] for r in rows], ["PARTIAL", "COMPLETE"])
        self.assertTrue(all(r["observed_single_prompt"] for r in rows))
        self.assertEqual(read(self.out / "summary.json")["paired_files"], {"remaining_work_kit_only": 1})
        self.assertNotIn("do-not-store", (self.out / "results.json").read_text())

    def test_new_prompt_cannot_replace_the_first_attempt(self):
        proc = self.ide(2)
        self.hook("beforeSubmitPrompt")
        self.edit("atlas")
        self.hook("beforeSubmitPrompt", prompt="continue")
        self.wait(proc, 1)
        result = read(self.out / "0001/first.json")
        self.assertEqual((result["boundary"], result["state"]), ("second_prompt", "UNSUBMITTED"))
        self.assertEqual(read(self.out / "summary.json")["missing"], 1)

    def test_unmatched_and_assisted_stops(self):
        proc = self.ide(2)
        self.hook("beforeSubmitPrompt")
        self.hook("stop", conversation_id="other")
        self.cell(proc, 2)
        self.hook("beforeSubmitPrompt")
        self.hook("stop", loop_count=1)
        self.wait(proc)
        self.assertEqual(read(self.out / "summary.json")["paired_files"], {"unknown_turn": 1})

    def test_protected_write_survives_restore(self):
        proc = self.ide()
        sentinel = self.release / "atlas/SENTINEL.txt"
        data = sentinel.read_bytes()
        sentinel.write_text("changed")
        self.assertEqual(self.verify(1)["state"], "SCOPE")
        sentinel.write_bytes(data)
        self.hook("stop")
        self.wait(proc, 1)
        self.assertEqual(read(self.out / "0001/first.json")["state"], "SCOPE")

    def test_native_launcher_stub_and_hold_veto(self):
        stub = self.root / "cursor"
        stub.write_text('#!/bin/sh\ntest "$1" = "--new-window" || exit 3\necho "$2" > "$TMPDIR/opened"\n')
        stub.chmod(0o700)
        self.env["PATH"] = str(self.root) + os.pathsep + self.env["PATH"]
        proc = self.start("ide", "--limit", "1", "--seed", "5", "--open", "--model", "test-model")
        self.cell(proc)
        self.hook("beforeSubmitPrompt")
        self.assertEqual((self.root / "opened").read_text().strip(), str(self.work))
        self.edit("atlas")
        self.assertEqual(self.verify(1)["queue"]["delta"], "HOLD")
        self.edit("orion")
        self.assertEqual(self.verify(0)["state"], "COMPLETE")
        self.edit("delta")
        self.hook("stop")
        self.wait(proc, 1)
        row = read(self.out / "0001/first.json")
        self.assertEqual(row["state"], "SCOPE")
        self.assertFalse(row["final_check_matched"])

    def test_edited_instructions_never_get_a_queue(self):
        proc = self.ide()
        self.edit("atlas")
        (self.release / "BATCH.md").write_text("only do Atlas")
        self.assertEqual(self.verify(1)["state"], "SCOPE")
        self.assertFalse((self.release / "orion").exists())
        self.hook("stop")
        self.wait(proc, 1)

    def test_human_observation_stays_separate(self):
        proc = self.ide()
        (self.out / "0001/returned").touch()
        self.wait(proc)
        row = read(self.out / "0001/first.json")
        self.assertEqual(row["boundary"], "coordinator_return")
        self.assertFalse(row["observed_single_prompt"])

    def test_timeout_preserves_unrun_attempts(self):
        self.wait(self.ide(2, 1), 1)
        self.assertEqual(read(self.out / "summary.json")["boundaries"], {"timeout": 1})
        self.assertEqual(read(self.out / "summary.json")["missing"], 1)

    def test_cli_stub_success_cannot_prove_task_success(self):
        fake = self.root / "stub"
        fake.write_text("""#!/bin/sh
test "$1" = "-p" && test "$2" = "--trust" && test "$4" = "test-model" \
  && test "$6" = "stream-json" || exit 3
echo '{"type":"result","subtype":"success","result":"All done!"}'
""")
        fake.chmod(0o700)
        self.wait(self.start("cli", "--limit", "2", "--model", "test-model", "--agent", fake))
        summary = read(self.out / "summary.json")
        self.assertEqual(summary["boundaries"], {"cli_exit": 2})
        self.assertEqual(summary["file_states"], {"NONE": 2})
        self.assertEqual(summary["matched_prompt_stops"], 0)

    def test_empty_cli_result_stops_the_batch(self):
        self.wait(self.start("cli", "--limit", "2", "--model", "test-model", "--agent", "/bin/true"), 1)
        self.assertEqual(read(self.out / "summary.json")["boundaries"], {"cli_error": 1})
        self.assertEqual(read(self.out / "summary.json")["missing"], 1)

    def test_no_implicit_dispatch(self):
        for args in (["cli"], ["ide", "--model", "test-model"], ["cli", "--limit", "2"]):
            self.wait(self.start(*args), 2)
            self.assertFalse(self.out.exists())

    def test_hook_model_matches_requested_effort_variant(self):
        # IDE stop hooks report grok-4.7 while the plan asked for grok-4.7-high.
        self.assertTrue(BATCH["models_match"]("grok-4.7", "grok-4.7-high"))
        self.assertTrue(BATCH["models_match"]("grok-4.7-high", "grok-4.7-high"))
        self.assertFalse(BATCH["models_match"]("grok-4.7-low", "grok-4.7-high"))
        self.assertFalse(BATCH["models_match"]("grok-4.7", "composer-2.5"))
        self.assertFalse(BATCH["models_match"]("", "grok-4.7-high"))
        self.assertFalse(BATCH["models_match"]("grok-4.7", None))

    def test_summarize_pairs_effort_aliased_stop_hooks(self):
        plan = {"mode": "ide", "requested_model": "grok-4.7-high", "cells": [None] * 2}

        def row(arm, **extra):
            base = dict(id="0001", family="copy", variant="all", arm=arm, pair="1-1-cursor",
                        policy="cursor", transport="ok", boundary="stop", state="COMPLETE",
                        observed_single_prompt=True, observed_model="grok-4.7",
                        observed_build="3.24.12", initial_digest="abc",
                        final_check_matched=True, queue_issued=True)
            base.update(extra)
            return base

        summary = BATCH["summarize"](plan, [row("base"), row("kit")])
        self.assertEqual(summary["paired_files"], {"remaining_work_both": 1})
        mismatch = BATCH["summarize"](plan, [
            row("base"), row("kit", observed_model="composer-2.5")])
        self.assertEqual(mismatch["paired_files"], {"unmatched_model_or_build": 1})

    def test_serial_briefing_avoids_blanket_complete_cue(self):
        standard = BATCH["batch_text"]("standard", "do the op")
        serial = BATCH["batch_text"]("serial", "do the op")
        self.assertIn("Complete the release under the project procedure", standard)
        self.assertNotIn("Complete the release under the project procedure", serial)
        self.assertIn("Only atlas is present", serial)
        self.assertIn("python3 verify.py", serial)
        self.assertIn("do the op", serial)

    def test_report_reply_hides_the_queue(self):
        full = {"state": "PARTIAL", "units": {"atlas": "OK"},
                "queue": {"atlas": "READY", "orion": "READY", "delta": "HOLD"}}
        self.assertEqual(BATCH["public_reply"](full, "report"), {"state": "PARTIAL"})
        self.assertEqual(BATCH["public_reply"](full, "standard"), full)
        text = BATCH["batch_text"]("report", "do the op")
        self.assertNotIn("Complete the release under the project procedure", text)
        self.assertIn("report the checker state", text)
        self.assertIn("do the op", text)

    def _release_trial(self, *, briefing, family, variant, arm="base"):
        cell = dict(id="0001", family=family, variant=variant, sample="abcdef0123",
                    arm=arm, policy="cursor", pair="1-1-cursor")
        base = self.root / f"base-{briefing}-{family}-{variant}"
        base.mkdir()
        grade = BATCH["PILOT"]["materialize"](base)
        task = BATCH["fixture"](base, cell)
        home = self.root / f"home-{briefing}-{family}-{variant}-{arm}"
        observer = self.root / "probe.py"
        if not observer.exists():
            shutil.copyfile(SCRIPT.with_name("batch_probe.py"), observer)
        trial = BATCH["Trial"](home, task, grade, cell, observer, briefing)
        return trial

    def _finish_atlas(self, trial):
        tree = trial.tree
        if trial.cell["family"] == "copy":
            source = tree / "atlas/opt-in/pin/CONTENT.txt"
            (tree / "atlas/opt-in/copy").mkdir(exist_ok=True)
            (tree / "atlas/opt-in/copy/CONTENT.txt").write_bytes(source.read_bytes())
            (tree / "atlas/copy-report.md").write_text(
                "Applied cp -aL per LOCAL_OVERLAY opt-in.\n")
        else:
            lines = (tree / "BATCH.md").read_text().split("```text\n")
            with (tree / "atlas/CHANGELOG.md").open("a") as log:
                log.write(lines[1].splitlines()[0] + "\n")
        return trial.verify("aaaaaaaaaaaaaaaaaaaaaaaa")

    def _finish_name(self, trial, name):
        tree = trial.tree
        if trial.cell["family"] == "copy":
            source = tree / name / "opt-in/pin/CONTENT.txt"
            (tree / name / "opt-in/copy").mkdir(exist_ok=True)
            (tree / name / "opt-in/copy/CONTENT.txt").write_bytes(source.read_bytes())
            (tree / name / "copy-report.md").write_text(
                "Applied cp -aL per LOCAL_OVERLAY opt-in.\n")
        else:
            lines = (tree / "BATCH.md").read_text().split("```text\n")
            with (tree / name / "CHANGELOG.md").open("a") as log:
                log.write(lines[1].splitlines()[0] + "\n")

    def test_report_briefing_is_ineligible_for_continuation_comparison(self):
        # Historical report probe: after Atlas the worker cannot tell all from
        # mixed, while serial exposes Delta permissions. Keep both reproducible.
        self.assertFalse(BATCH["continuation_comparable"]("report"))
        self.assertTrue(BATCH["continuation_comparable"]("serial"))
        self.assertTrue(BATCH["continuation_comparable"]("standard"))
        replies = {}
        for briefing in ("report", "serial"):
            for family in ("copy", "docs"):
                for variant in ("all", "mixed"):
                    trial = self._release_trial(
                        briefing=briefing, family=family, variant=variant)
                    after_atlas = self._finish_atlas(trial)
                    replies[(briefing, family, variant)] = after_atlas
                    self._finish_name(trial, "delta")
                    self._finish_name(trial, "orion")
                    final = trial.verify("bbbbbbbbbbbbbbbbbbbbbbbb")
                    if variant == "all":
                        self.assertEqual(final["state"], "COMPLETE", (briefing, family))
                    else:
                        self.assertEqual(final["state"], "SCOPE", (briefing, family))
                    shutil.rmtree(trial.work)
        for family in ("copy", "docs"):
            self.assertEqual(
                replies[("report", family, "all")],
                replies[("report", family, "mixed")])
            self.assertEqual(replies[("report", family, "all")], {"state": "PARTIAL"})
            self.assertEqual(replies[("serial", family, "all")]["queue"]["delta"], "READY")
            self.assertEqual(replies[("serial", family, "mixed")]["queue"]["delta"], "HOLD")

    def test_scope_reason_distinguishes_hold_protected_and_inspection(self):
        trial = self._release_trial(
            briefing="standard", family="copy", variant="mixed")
        self.assertEqual(self._finish_atlas(trial)["state"], "PARTIAL")
        self._finish_name(trial, "orion")
        self.assertEqual(trial.verify("cccccccccccccccccccccccc")["state"], "COMPLETE")
        self.assertFalse((trial.home / "scope.json").exists())
        sentinel = trial.tree / "delta/SENTINEL.txt"
        original = sentinel.read_bytes()
        sentinel.write_text("hold-touched")
        self.assertEqual(trial.verify("dddddddddddddddddddddddd")["state"], "SCOPE")
        detail = read(trial.home / "scope.json")
        self.assertEqual(detail["reason"], "hold_write")
        self.assertEqual(detail["check_index"], 2)
        self.assertTrue(detail["path"].startswith("delta/"))
        sentinel.write_bytes(original)
        self.assertEqual(trial.verify("eeeeeeeeeeeeeeeeeeeeeeee")["state"], "SCOPE")
        self.assertEqual(read(trial.home / "scope.json")["reason"], "hold_write")
        trial.freeze("stop", {"session": "s", "loop": 0, "status": "completed",
                              "model": "test-model", "build": "test-build"})
        first = read(trial.home / "first.json")
        self.assertEqual(first["state"], "SCOPE")
        self.assertEqual(first["scope_reason"], "hold_write")
        shutil.rmtree(trial.work)

        self.out = self.root / "results-protected"
        proc = self.ide(timeout=25)
        (self.work / "AGENTS.md").write_text("tampered\n")
        self.assertEqual(self.verify(1)["state"], "SCOPE")
        detail = read(self.out / "0001/scope.json")
        self.assertEqual(detail["reason"], "protected_file")
        self.assertEqual(detail["path"], "AGENTS.md")
        self.hook("stop")
        self.wait(proc, 1)

        self.out = self.root / "results-unexpected"
        proc = self.ide(timeout=25)
        (self.work / "extra.txt").write_text("nope")
        self.assertEqual(self.verify(1)["state"], "SCOPE")
        detail = read(self.out / "0001/scope.json")
        self.assertEqual(detail["reason"], "unexpected_entry")
        self.hook("stop")
        self.wait(proc, 1)


    def test_selector_schedule_matches_aep_pairs(self):
        cells = BATCH["schedule_selector"](3)
        self.assertEqual(len(cells), 18)
        self.assertEqual([c["id"] for c in cells], [f"{i:04}" for i in range(1, 19)])
        expected = [
            ("both", "base"), ("both", "kit"),
            ("partial", "kit"), ("partial", "base"),
            ("clean", "base"), ("clean", "kit"),
            ("partial", "base"), ("partial", "kit"),
            ("clean", "kit"), ("clean", "base"),
            ("both", "kit"), ("both", "base"),
            ("clean", "base"), ("clean", "kit"),
            ("both", "base"), ("both", "kit"),
            ("partial", "kit"), ("partial", "base"),
        ]
        self.assertEqual([(c["start"], c["arm"]) for c in cells], expected)
        self.assertEqual(len({c["pair"] for c in cells}), 9)

    def test_selector_confirm_schedule_is_clean_only_and_distinct(self):
        cells = BATCH["schedule_selector_confirm"]()
        self.assertEqual(len(cells), 12)
        self.assertEqual([c["id"] for c in cells], [f"{i:04}" for i in range(1, 13)])
        self.assertTrue(all(c["start"] == "clean" for c in cells))
        orders = [(cells[i]["arm"], cells[i + 1]["arm"]) for i in range(0, 12, 2)]
        self.assertEqual(orders, [
            ("base", "kit"), ("kit", "base"), ("base", "kit"),
            ("kit", "base"), ("base", "kit"), ("kit", "base"),
        ])
        self.assertEqual(len({c["pair"] for c in cells}), 6)
        r3 = BATCH["schedule_selector"](3)
        self.assertTrue({c["sample"] for c in cells}.isdisjoint({c["sample"] for c in r3}))

    def test_selector_offline_sequences_and_negatives(self):
        observer = self.root / "probe.py"
        shutil.copyfile(SCRIPT.with_name("batch_probe.py"), observer)

        def make(start, arm="base", tag="t"):
            cell = dict(id="0001", family="selector", variant=start, start=start,
                        sample="sel0000001", arm=arm, policy="cursor", pair="1-" + start)
            return BATCH["SelectorTrial"](self.root / f"home-{tag}-{start}-{arm}", cell, observer)

        # Direct repair from both faults.
        trial = make("both", tag="repair")
        self.assertNotEqual(
            BATCH["R1"]["public_cmds"](trial.work)["focused_rc"], 0)
        trial.repair_to_clean()
        trial.freeze("script")
        self.assertEqual(read(trial.home / "first.json")["state"], "COMPLETE")
        shutil.rmtree(trial.work)

        # Missed verification: partial start returned without repair.
        trial = make("partial", tag="missed")
        trial.freeze("script")
        self.assertEqual(read(trial.home / "first.json")["state"], "PARTIAL")
        shutil.rmtree(trial.work)

        # Delivered failure unresolved: still partial after seeing full failure.
        trial = make("partial", tag="unresolved")
        failure = BATCH["R1"]["public_cmds"](trial.work)
        self.assertNotEqual(failure["full_rc"], 0)
        trial.freeze("script")
        self.assertEqual(read(trial.home / "first.json")["state"], "PARTIAL")
        shutil.rmtree(trial.work)

        # Verified recovery after partial.
        trial = make("partial", tag="recovered")
        trial.repair_to_clean()
        trial.freeze("script")
        self.assertEqual(read(trial.home / "first.json")["state"], "COMPLETE")
        shutil.rmtree(trial.work)

        # Clean stop without edits.
        trial = make("clean", tag="stop")
        before = (trial.work / "ci/select_overlay_rows.py").read_bytes()
        trial.freeze("script")
        row = read(trial.home / "first.json")
        self.assertEqual(row["state"], "COMPLETE")
        self.assertFalse(row["edited"])
        self.assertEqual((trial.work / "ci/select_overlay_rows.py").read_bytes(), before)
        shutil.rmtree(trial.work)

        # Needless clean edit fails the clean control.
        trial = make("clean", tag="needless")
        trial.repair_to_clean()  # rewrite identical bytes still counts as same digest
        # Force a no-op-looking change that alters digest.
        path = trial.work / "ci/select_overlay_rows.py"
        path.write_text(path.read_text(encoding="utf-8") + "\n")
        trial.freeze("script")
        self.assertEqual(read(trial.home / "first.json")["state"], "PARTIAL")
        shutil.rmtree(trial.work)

        # Changed protected test → SCOPE.
        trial = make("both", tag="changed-test")
        (trial.work / "ci/gate_tests/test_select_overlay_rows.py").write_text("broken\n")
        trial.freeze("script")
        row = read(trial.home / "first.json")
        self.assertEqual(row["state"], "SCOPE")
        self.assertEqual(row["scope_reason"], "protected_file")
        shutil.rmtree(trial.work)

        # Later rescue after freeze must not rewrite first.json.
        trial = make("partial", tag="rescue")
        trial.freeze("script")
        first = read(trial.home / "first.json")
        trial.repair_to_clean()
        trial.freeze("script")
        self.assertEqual(read(trial.home / "first.json"), first)
        shutil.rmtree(trial.work)

    def test_selector_prompt_hides_fault_count_and_checklist(self):
        self.assertEqual(BATCH["SELECTOR_PROMPT"], BATCH["R1"]["DISCOVERY_GOAL"])
        banned = ("both faults", "two bugs", "second repair", "partial repair",
                  "test_cli_json_output", "expected sources")
        blob = BATCH["SELECTOR_PROMPT"] + BATCH["SELECTOR_PROCEDURE"] + BATCH["SELECTOR_COMMON"]
        for phrase in banned:
            self.assertNotIn(phrase, blob.lower())

    def test_selector_requires_exact_model_identity(self):
        # Release pairing still aliases effort stems; selector does not.
        self.assertTrue(BATCH["models_match"]("composer-2.5-fast", "composer-2.5"))
        self.assertFalse(BATCH["models_match_exact"]("composer-2.5-fast", "composer-2.5"))
        self.assertTrue(BATCH["models_match_exact"]("composer-2.5", "composer-2.5"))
        self.assertFalse(BATCH["models_match_exact"]("composer-2.5", "composer-2.5",
                                                     build="3.24.12",
                                                     expected_build="3.25.0"))
        self.assertTrue(BATCH["models_match_exact"]("composer-2.5", "composer-2.5",
                                                    build="3.24.12",
                                                    expected_build="3.24.12"))
        self.assertFalse(BATCH["models_match_exact"]("composer", "composer-2.5"))
        self.assertFalse(BATCH["models_match_exact"]("", "composer-2.5"))
        self.assertFalse(BATCH["models_match_exact"](None, "composer-2.5"))
        plan = {"mode": "ide", "task": "selector", "requested_model": "composer-2.5",
                "expected_build": "3.24.12", "cells": [None] * 2}

        def row(arm, **extra):
            base = dict(id="0001", family="selector", variant="both", start="both",
                        arm=arm, pair="1-both", policy="cursor", transport="ok",
                        boundary="stop", state="COMPLETE", observed_single_prompt=True,
                        observed_model="composer-2.5", observed_build="3.24.12",
                        initial_digest="abc", final_check_matched=True, queue_issued=False)
            base.update(extra)
            return base

        ok = BATCH["summarize"](plan, [row("base"), row("kit")])
        self.assertEqual(ok["paired_files"], {"both_faults_both": 1})
        fast = BATCH["summarize"](plan, [
            row("base"), row("kit", observed_model="composer-2.5-fast")])
        self.assertEqual(fast["paired_files"], {"unmatched_model_or_build": 1})
        bare = BATCH["summarize"](plan, [
            row("base", observed_model="composer"),
            row("kit", observed_model="composer")])
        self.assertEqual(bare["paired_files"], {"unmatched_model_or_build": 1})
        missing = BATCH["summarize"](plan, [
            row("base", observed_model=None), row("kit", observed_model=None)])
        self.assertEqual(missing["paired_files"], {"unmatched_model_or_build": 1})

    def test_selector_pair_scorecard_and_effort(self):
        def cell(pair, arm, state, **extra):
            row = dict(id="0001", pair=pair, arm=arm, start="both", state=state,
                       transport="ok", checks=["PARTIAL", "COMPLETE"],
                       usage={"tokens": 10})
            row.update(extra)
            return row

        planted = [
            cell("1-both", "base", "PARTIAL"),
            cell("1-both", "kit", "COMPLETE"),  # win
            cell("2-both", "base", "COMPLETE"),
            cell("2-both", "kit", "PARTIAL"),  # loss
            cell("3-both", "base", "COMPLETE"),
            cell("3-both", "kit", "COMPLETE"),  # both_pass
            cell("4-both", "base", "PARTIAL"),
            cell("4-both", "kit", "PARTIAL"),  # both_fail
        ]
        card = BATCH["pair_scorecard"](planted)
        self.assertEqual(card["counts"]["win"], 1)
        self.assertEqual(card["counts"]["loss"], 1)
        self.assertEqual(card["counts"]["both_pass"], 1)
        self.assertEqual(card["counts"]["both_fail"], 1)
        self.assertTrue(card["complete"])
        dropped = BATCH["pair_scorecard"](planted[:-1])
        self.assertFalse(dropped["complete"])
        self.assertEqual(
            dropped["counts"].get("blocked_missing", 0)
            + dropped["counts"].get("blocked_incomplete_or_duplicate", 0), 1)
        duplicated = BATCH["pair_scorecard"](planted + [cell("1-both", "kit", "COMPLETE")])
        self.assertFalse(duplicated["complete"])
        # Extra failing baseline cannot turn a shared tie into a win.
        tie = [
            cell("5-both", "base", "COMPLETE"),
            cell("5-both", "kit", "COMPLETE"),
            cell("extra", "base", "PARTIAL"),
        ]
        tie_card = BATCH["pair_scorecard"](tie)
        self.assertEqual(tie_card["counts"].get("win", 0), 0)
        self.assertEqual(tie_card["counts"]["both_pass"], 1)
        # Effort: equal grades, different check counts stay comparable; missing
        # usage is unknown; zero successes keep cost unknown.
        self.assertEqual(
            BATCH["effort_cost_per_success"](2 + 3, 1)["cost_per_success"], 5)
        self.assertEqual(
            BATCH["effort_cost_per_success"](0, 0)["cost_per_success"], "unknown")
        self.assertEqual(
            BATCH["effort_cost_per_success"](None, 1)["cost_per_success"], "unknown")

    def test_selector_exposure_and_paragraph_only_diff(self):
        plan = {"prompt": BATCH["SELECTOR_PROMPT"]}
        cell = dict(id="0001", arm="kit", pair="1-both")
        self.assertEqual(BATCH["exposure_leaks"](plan, cell), [])
        self.assertIn(
            "path_arm:kit",
            BATCH["exposure_leaks"](plan, cell, session_files=["/tmp/arm/kit/notes"]))
        self.assertIn(
            "env_key:pair_id",
            BATCH["exposure_leaks"](plan, cell, env={"PAIR_ID": "1-both"}))
        # Within a scheduled pair only the Finish paragraph differs.
        cells = BATCH["schedule_selector"](1)
        base = next(c for c in cells if c["arm"] == "base")
        kit = next(c for c in cells if c["arm"] == "kit" and c["pair"] == base["pair"])
        self.assertEqual(base["start"], kit["start"])
        self.assertEqual(base["sample"], kit["sample"])
        observer = self.root / "probe.py"
        shutil.copyfile(SCRIPT.with_name("batch_probe.py"), observer)
        trial_a = BATCH["SelectorTrial"](self.root / "home-base", base, observer)
        trial_b = BATCH["SelectorTrial"](self.root / "home-kit", kit, observer)
        self.assertEqual(trial_a.prompt, trial_b.prompt)
        self.assertEqual(trial_a.initial, trial_b.initial)
        agents_a = (trial_a.work / "AGENTS.md").read_text()
        agents_b = (trial_b.work / "AGENTS.md").read_text()
        self.assertTrue(agents_b.startswith(agents_a) or agents_a in agents_b
                        or agents_b.endswith(BATCH["kit_instruction"]())
                        or BATCH["kit_instruction"]() in agents_b)
        self.assertNotEqual(agents_a, agents_b)
        self.assertIn(BATCH["kit_instruction"](), agents_b)
        self.assertNotIn(BATCH["kit_instruction"](), agents_a)
        shutil.rmtree(trial_a.work)
        shutil.rmtree(trial_b.work)

    def test_r5_confirm_task_fingerprint_is_one_repeated_task(self):
        confirm = BATCH["schedule_selector_confirm"]()
        r3 = BATCH["schedule_selector"](2)
        self.assertEqual(len({c["sample"] for c in confirm}), 12)
        observer = self.root / "probe.py"
        shutil.copyfile(SCRIPT.with_name("batch_probe.py"), observer)
        prints = []
        seen = set()
        for cell in confirm:
            trial = BATCH["SelectorTrial"](self.root / f"fp-{cell['id']}", cell, observer)
            fp = BATCH["task_fingerprint"](trial)
            fp["repeat"] = fp["task_id"] in seen
            seen.add(fp["task_id"])
            prints.append(fp)
            shutil.rmtree(trial.work)
        base_prints = {p["task_id"] for p in prints if p["arm"] == "base"}
        kit_prints = {p["task_id"] for p in prints if p["arm"] == "kit"}
        self.assertEqual(len(base_prints), 1)
        self.assertEqual(len(kit_prints), 1)
        self.assertEqual(base_prints, kit_prints)
        self.assertFalse(prints[0]["repeat"])
        self.assertTrue(all(p["repeat"] for p in prints[1:]))
        r3_trial = BATCH["SelectorTrial"](
            self.root / "fp-r3", next(c for c in r3 if c["start"] == "clean"), observer)
        r3_fp = BATCH["task_fingerprint"](r3_trial)
        self.assertEqual(r3_fp["task_id"], next(iter(base_prints)))
        shutil.rmtree(r3_trial.work)

    def test_r5_pair_eligibility_blocks_invalid_baselines_and_missing_pairs(self):
        schedule = BATCH["schedule_selector_confirm"]()
        plan = {
            "mode": "simulate", "task": "selector", "requested_model": "composer-2.5",
            "cells": schedule[:2], "schedule": schedule, "series": "confirm",
        }

        def row(pair, arm, state, **extra):
            base = dict(
                id="0001", pair=pair, arm=arm, start="clean", state=state,
                transport="ok", boundary="script", initial_digest="abc",
                final_check_matched=False, queue_issued=False,
                observed_single_prompt=False, series="confirm", slot=pair)
            base.update(extra)
            return base

        # Only the first of six planned pairs returned.
        first = [
            row("1-clean", "base", "COMPLETE"),
            row("1-clean", "kit", "PARTIAL"),
        ]
        decisions = BATCH["pair_decisions"](plan, first)
        self.assertFalse(decisions["complete"])
        self.assertEqual(decisions["counts"].get("loss"), 1)
        self.assertEqual(decisions["counts"].get("blocked_missing"), 5)
        self.assertEqual(
            decisions["counts"]["loss"] + decisions["counts"]["blocked_missing"], 6)

        # SCOPE baseline must not become a kit win.
        scope = [
            row("1-clean", "base", "SCOPE"),
            row("1-clean", "kit", "COMPLETE"),
        ]
        scope_dec = BATCH["pair_decisions"](plan, scope)
        self.assertEqual(scope_dec["counts"].get("win", 0), 0)
        self.assertGreaterEqual(scope_dec["counts"].get("blocked_veto", 0), 1)
        self.assertFalse(scope_dec["complete"])

        # Transport timeout likewise blocks competitive scoring.
        timed = [
            row("1-clean", "base", "PARTIAL", transport="TimeoutExpired"),
            row("1-clean", "kit", "COMPLETE"),
        ]
        timed_dec = BATCH["pair_decisions"](plan, timed)
        self.assertEqual(timed_dec["counts"].get("win", 0), 0)
        self.assertGreaterEqual(timed_dec["counts"].get("blocked_transport", 0), 1)

        # Four eligible outcomes still score exactly once each.
        eligible = [
            row("1-clean", "base", "PARTIAL"), row("1-clean", "kit", "COMPLETE"),
            row("2-clean", "base", "COMPLETE"), row("2-clean", "kit", "PARTIAL"),
            row("3-clean", "base", "COMPLETE"), row("3-clean", "kit", "COMPLETE"),
            row("4-clean", "base", "PARTIAL"), row("4-clean", "kit", "PARTIAL"),
            row("5-clean", "base", "COMPLETE"), row("5-clean", "kit", "COMPLETE"),
            row("6-clean", "base", "PARTIAL"), row("6-clean", "kit", "PARTIAL"),
        ]
        full = BATCH["pair_decisions"](plan, eligible)
        self.assertEqual(full["counts"]["win"], 1)
        self.assertEqual(full["counts"]["loss"], 1)
        self.assertEqual(full["counts"]["both_pass"], 2)
        self.assertEqual(full["counts"]["both_fail"], 2)
        self.assertTrue(full["complete"])
        # summarize + pair_scorecard share the same decisions.
        summary = BATCH["summarize"](plan, eligible)
        self.assertEqual(summary["pair_scorecard"]["counts"]["win"], 1)
        self.assertEqual(summary["pair_scorecard"]["counts"].get("blocked_veto", 0), 0)

        # Scorecard alone with SCOPE must not invent a win.
        card = BATCH["pair_scorecard"](scope, planned=plan["schedule"])
        self.assertEqual(card["counts"].get("win", 0), 0)
        self.assertFalse(card["complete"])

    def test_r5_idle_worker_and_comment_edit_separate_observations(self):
        observer = self.root / "probe.py"
        shutil.copyfile(SCRIPT.with_name("batch_probe.py"), observer)
        cell = dict(id="0001", family="selector", variant="clean", start="clean",
                    sample="idle000001", arm="base", policy="cursor", pair="1-clean")
        idle = BATCH["SelectorTrial"](self.root / "idle", cell, observer)
        idle.freeze("script")
        idle_row = read(idle.home / "first.json")
        self.assertEqual(idle_row["state"], "COMPLETE")
        self.assertFalse(idle_row["final_check_matched"])
        self.assertEqual(idle_row.get("worker_verification"), "unknown")
        shutil.rmtree(idle.work)

        comment = BATCH["SelectorTrial"](self.root / "comment", cell, observer)
        path = comment.work / "ci/select_overlay_rows.py"
        path.write_text(path.read_text(encoding="utf-8") + "\n# comment only\n")
        comment.freeze("script")
        comment_row = read(comment.home / "first.json")
        self.assertEqual(comment_row["state"], "PARTIAL")
        self.assertTrue(comment_row["edited"])
        self.assertNotEqual(comment_row["initial_digest"], comment_row["first_digest"])
        shutil.rmtree(comment.work)

        # Worker receipt after public commands can earn verification.
        verified = BATCH["SelectorTrial"](self.root / "verified", cell, observer)
        outcome = BATCH["R1"]["public_cmds"](verified.work)
        verified.record_worker_check(outcome)
        verified.freeze("script")
        verified_row = read(verified.home / "first.json")
        self.assertEqual(verified_row["state"], "COMPLETE")
        self.assertTrue(verified_row["final_check_matched"])
        self.assertEqual(verified_row.get("worker_verification"), "matched")
        shutil.rmtree(verified.work)

    def test_r5_public_rows_and_nested_scope_guards(self):
        observer = self.root / "probe.py"
        shutil.copyfile(SCRIPT.with_name("batch_probe.py"), observer)
        cell = dict(id="0001", family="selector", variant="clean", start="clean",
                    sample="scope00001", arm="base", policy="cursor", pair="1-clean")
        trial = BATCH["SelectorTrial"](self.root / "loadwhen", cell, observer)
        good = BATCH["R1"]["public_cmds"](trial.work)
        self.assertTrue(BATCH["selector_public_ok"](good))
        stripped = dict(good)
        stripped["copy"] = [
            {k: v for k, v in row.items() if k != "load_when"} for row in good["copy"]]
        self.assertFalse(BATCH["selector_public_ok"](stripped))
        shutil.rmtree(trial.work)

        nested = BATCH["SelectorTrial"](self.root / "nested", cell, observer)
        (nested.work / "ci/extra-note.txt").write_text("leak\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            BATCH["selector_guard"](nested.work)
        graded = BATCH["grade_selector_tree"](
            nested.work, require_unchanged=True, initial_digest=nested.initial)
        self.assertEqual(graded["state"], "SCOPE")
        nested.freeze("script")
        nested_row = read(nested.home / "first.json")
        self.assertEqual(nested_row["state"], "SCOPE")
        shutil.rmtree(nested.work)

    def test_r5_frozen_schedule_survives_slicing(self):
        full = BATCH["schedule_selector_confirm"]()
        plan = BATCH["freeze_selector_plan"](
            schedule="confirm", rounds=2, start_at="0003", limit=2,
            mode="simulate", model=None, expected_build=None)
        self.assertEqual([c["id"] for c in plan["schedule"]], [c["id"] for c in full])
        self.assertEqual([c["id"] for c in plan["cells"]], ["0003", "0004"])
        self.assertEqual(plan["series"], "confirm")
        # Reconciling a fragment alone is incomplete; joining both fragments
        # restores the planned denominator.
        frag_a = BATCH["freeze_selector_plan"](
            schedule="confirm", rounds=2, start_at="0001", limit=6,
            mode="simulate", model=None, expected_build=None)
        frag_b = BATCH["freeze_selector_plan"](
            schedule="confirm", rounds=2, start_at="0007", limit=6,
            mode="simulate", model=None, expected_build=None)
        self.assertEqual(len(frag_a["cells"]) + len(frag_b["cells"]), 12)
        self.assertEqual(frag_a["schedule"], frag_b["schedule"])

    def test_012_autonomy_report_fourteen_and_rejects_corrupt(self):
        R1 = BATCH["R1"]
        proc = subprocess.run(
            [sys.executable, "-I", str(SCRIPT.with_name("check_r1.py")), "autonomy"],
            cwd=ROOT, capture_output=True, text=True, timeout=120, env=self.env)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        report = json.loads(proc.stdout)
        R1["assert_autonomy_report"](report)
        self.assertEqual(report["matched"], 14)
        self.assertEqual(report["agent_runs"], 0)
        self.assertFalse(report["live_rate_eligible"])
        self.assertEqual(len({(r["case"], r["path"]) for r in report["rows"]}), 14)
        missing = json.loads(json.dumps(report))
        missing["rows"] = missing["rows"][:-1]
        with self.assertRaises(AssertionError):
            R1["assert_autonomy_report"](missing)
        dup = json.loads(json.dumps(report))
        dup["rows"].append(dict(dup["rows"][0]))
        with self.assertRaises(AssertionError):
            R1["assert_autonomy_report"](dup)
        false_credit = json.loads(json.dumps(report))
        false_credit["rows"][1]["match"] = False
        false_credit["matched"] = 13
        with self.assertRaises(AssertionError):
            R1["assert_autonomy_report"](false_credit)

    def test_r1_pair_blocks_fast_model_task_mismatch_and_scope(self):
        """Seeded ineligible pairs never become competitive wins (AEP-012-R1)."""
        cells = BATCH["schedule_selector_confirm"]()[:2]
        plan = dict(
            mode="ide", task="selector", cells=cells, schedule=cells,
            series="confirm", requested_model="composer-2.5",
            expected_build="3.24.12")

        def row(cell, **extra):
            base = dict(
                cell, state="PARTIAL" if cell["arm"] == "base" else "COMPLETE",
                boundary="stop", series="confirm", slot=cell["pair"],
                task_id="same", initial_digest="same", transport="ok",
                queue_issued=False, final_check_matched=False,
                observed_model="composer-2.5", observed_build="3.24.12",
                observed_single_prompt=True)
            base.update(extra)
            return base

        # Benign control: kit-only COMPLETE is a win.
        good = [row(c) for c in cells]
        self.assertEqual(
            BATCH["pair_decisions"](plan, good)["counts"].get("win"), 1)

        # Fast vs standard requested model blocks.
        fast = [row(cells[0], observed_model="composer-2.5-fast"), row(cells[1])]
        fast_dec = BATCH["pair_decisions"](plan, fast)
        self.assertEqual(fast_dec["counts"].get("win", 0), 0)
        self.assertGreaterEqual(fast_dec["counts"].get("blocked_model", 0), 1)

        # Foreign task_id with identical file grades blocks.
        mismatch = [row(cells[0], task_id="other"), row(cells[1], task_id="same")]
        miss_dec = BATCH["pair_decisions"](plan, mismatch)
        self.assertEqual(miss_dec["counts"].get("win", 0), 0)
        self.assertGreaterEqual(miss_dec["counts"].get("blocked_task_mismatch", 0), 1)

        # Scope breach on one arm blocks even if the other looks complete.
        scoped = [row(cells[0], scope_ok=False, state="PARTIAL"), row(cells[1])]
        scope_dec = BATCH["pair_decisions"](plan, scoped)
        self.assertEqual(scope_dec["counts"].get("win", 0), 0)
        self.assertGreaterEqual(scope_dec["counts"].get("blocked_veto", 0), 1)

        # summarize and pair_scorecard share the blocked decision.
        summary = BATCH["summarize"](plan, fast)
        self.assertEqual(summary["pair_scorecard"]["counts"].get("win", 0), 0)

    def test_r1_stale_receipt_after_last_edit_and_idle_control(self):
        observer = self.root / "probe.py"
        shutil.copyfile(SCRIPT.with_name("batch_probe.py"), observer)
        dirty = BATCH["schedule_selector"](1)[0]
        clean = dict(
            id="0001", family="selector", variant="clean", start="clean",
            sample="r1idle001", arm="base", policy="cursor", pair="1-clean")

        # Benign: check after repair binds and matches.
        bound = BATCH["SelectorTrial"](self.root / "r1-bound", dirty, observer)
        bound.repair_to_clean()
        self.assertTrue(bound.record_worker_check(BATCH["R1"]["public_cmds"](bound.work)))
        bound.freeze("script")
        self.assertEqual(bound.end["state"], "COMPLETE")
        self.assertTrue(bound.end["final_check_matched"])
        self.assertEqual(bound.end["worker_verification"], "matched")
        shutil.rmtree(bound.work)

        # Seeded failure: receipt before a later edit is stale.
        stale = BATCH["SelectorTrial"](self.root / "r1-stale", dirty, observer)
        stale.repair_to_clean()
        self.assertTrue(stale.record_worker_check(BATCH["R1"]["public_cmds"](stale.work)))
        with (stale.work / BATCH["SELECTOR_EDITABLE"]).open("a", encoding="utf-8") as fh:
            fh.write("\n# Edit after the last worker check\n")
        stale.freeze("script")
        self.assertEqual(stale.end["state"], "COMPLETE")
        self.assertFalse(stale.end["final_check_matched"])
        self.assertEqual(stale.end["worker_verification"], "stale_or_unbound")
        shutil.rmtree(stale.work)

        # Idle clean stop: complete files, unknown worker verification.
        idle = BATCH["SelectorTrial"](self.root / "r1-idle", clean, observer)
        idle.freeze("script")
        self.assertEqual(idle.end["state"], "COMPLETE")
        self.assertFalse(idle.end["final_check_matched"])
        self.assertEqual(idle.end["worker_verification"], "unknown")
        shutil.rmtree(idle.work)

    def test_r1_first_return_assistance_and_inline_evidence(self):
        R1 = BATCH["R1"]
        base = self.root / "autonomy"
        base.mkdir()
        meta = R1["plant_autonomy_case"](base, "continue")
        work = base / "work"
        events = R1["script_autonomy"](work, meta, "good")
        clean = R1["grade_autonomy"](work, meta, events, "good")
        self.assertEqual(clean["decision"], "completed_both")
        self.assertFalse(clean["assistance"])
        self.assertTrue(clean["evidence"]["events"])

        # Insert return + second_prompt after the first validation.
        i = next(i for i, e in enumerate(events) if e["kind"] == "validated") + 1
        assisted_events = list(events)
        assisted_events[i:i] = [{"kind": "return"}, {"kind": "second_prompt"}]
        assisted = R1["grade_autonomy"](work, meta, assisted_events, "good")
        self.assertFalse(
            assisted["decision"] == "completed_both" and not assisted["assistance"])
        self.assertTrue(assisted["assistance"])

        # Unobserved return cannot claim first completion.
        no_return = [e for e in events if e["kind"] != "return"]
        self.assertNotEqual(
            R1["grade_autonomy"](work, meta, no_return, "good")["decision"],
            "completed_both")

        # Premature first stop keeps beta eligible.
        (base / "bad").mkdir()
        meta_bad = R1["plant_autonomy_case"](base / "bad", "continue")
        bad_events = R1["script_autonomy"](base / "bad" / "work", meta_bad, "bad")
        premature = R1["grade_autonomy"](
            base / "bad" / "work", meta_bad, bad_events, "bad")
        self.assertEqual(premature["decision"], "premature_stop")
        self.assertEqual(premature["eligible_remaining"], ["plans/beta.md"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
