#!/usr/bin/env python3
"""Public-path controls for the local Cursor batch. No model or desktop access."""
import json
import os
from pathlib import Path
import runpy
import shlex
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


if __name__ == "__main__":
    unittest.main(verbosity=2)
