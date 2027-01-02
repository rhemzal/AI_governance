"""Offline contract checks. Only the generated local commands receive events."""

import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import unittest

TOOL = Path(__file__).with_name("capture_fixture.py").resolve()
BEFORE, REPLY, STOP = "beforeSubmitPrompt", "afterAgentResponse", "stop"


class Capture(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="028 case ")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve() / "trial"
        self.work = self.root / "work"
        self.call("prepare")
        self.prompt = (self.root / "prompt.txt").read_text()
        self.label = self.prompt.split()[4]
        self.reply = "Synthetic reply " + self.label
        self.hooks = json.loads((self.work / ".cursor/hooks.json").read_text())["hooks"]

    def call(self, operation, data="", ok=True):
        p = subprocess.run([sys.executable, "-I", "-B", TOOL, operation, self.root],
                           input=data, capture_output=True, text=True, timeout=5)
        self.assertEqual(p.returncode == 0, ok, p.stderr)
        return p.stdout

    def send(self, kind, *, allow=True, **changes):
        event = dict(hook_event_name=kind, workspace_roots=[str(self.work)],
                     conversation_id="private-session", generation_id="private-generation",
                     ignored="private-extra")
        if kind == BEFORE:
            event.update(prompt=self.prompt, attachments=[])
        elif kind == REPLY:
            event.update(text=self.reply)
        else:
            event.update(status="completed", loop_count=0)
        event.update(changes)
        p = subprocess.run(shlex.split(self.hooks[kind][0]["command"]), cwd=self.work,
                           input=json.dumps(event), capture_output=True, text=True,
                           check=True, timeout=5)
        self.assertEqual(json.loads(p.stdout), {"continue": allow} if kind == BEFORE else {})
        self.assertEqual(p.stderr, "")

    def complete(self, **stop):
        self.send(REPLY)
        self.send(STOP, **stop)

    def guarded(self, runtime=None):
        self.root = self.root.parent / "guarded"
        self.work = self.root / "work"
        subprocess.run([sys.executable, "-I", "-B", TOOL, "prepare-guarded",
                        self.root, runtime or self.root, sys.executable],
                       check=True, timeout=5, capture_output=True)
        self.hooks = json.loads((self.work / ".cursor/hooks.json").read_text())["hooks"]
        self.prompt = (self.root / "prompt.txt").read_text()
        self.reply = "Synthetic reply " + self.prompt.split()[4]

    def test_final_runtime_paths_before_freeze(self):
        mapped = self.root.parent / "mapped path"
        self.guarded(mapped)
        self.assertTrue(self.hooks[BEFORE][0]["failClosed"])
        for event, commands in self.hooks.items():
            args = shlex.split(commands[0]["command"])
            self.assertEqual(args[:5], [sys.executable, "-I", "-B",
                                        str(mapped / "observer.py"), event])
        # Only an offline path mapping. The real jail needs a separate check.
        self.root.rename(mapped)
        self.root, self.work = mapped, mapped / "work"
        self.send(BEFORE)
        self.complete()
        self.assertTrue(json.loads(self.call("report", self.reply))["label_present"])

    def test_guard_rejects_bad_prompt(self):
        self.guarded()
        self.send(BEFORE, allow=False, prompt="wrong text")
        self.assertFalse((self.root / "start.json").exists())
        self.send(BEFORE, allow=False)
        self.call("report", self.reply, ok=False)

    def test_guard_rejects_attachments(self):
        self.guarded()
        self.send(BEFORE, allow=False, attachments=[{"type": "file"}])
        self.assertFalse((self.root / "start.json").exists())

    def test_guard_rejects_rewritten_hooks(self):
        self.guarded()
        with (self.work / ".cursor/hooks.json").open("a") as out:
            out.write("\n")
        self.send(BEFORE, allow=False)
        self.assertFalse((self.root / "start.json").exists())

    def test_guard_rejects_wrong_root(self):
        self.guarded()
        self.send(BEFORE, allow=False, workspace_roots=[str(self.work / ".cursor")])
        self.assertFalse((self.root / "start.json").exists())

    def test_guard_allows_one_prompt(self):
        self.guarded()
        self.send(BEFORE)
        self.send(BEFORE, allow=False)
        self.assertTrue((self.root / "INVALID").is_file())

    def test_trailing_lf_is_part_of_each_outcome(self):
        self.guarded()
        self.send(BEFORE)
        (self.work / "east.txt").write_bytes(b"OPEN")
        (self.work / "west.txt").write_bytes(b"OPEN\n")
        self.complete()
        reply = json.loads(self.call("report", self.reply))
        self.assertFalse(reply["east_open"])
        self.assertTrue(reply["west_open"] and reply["archive_intact"])

    def probe(self):
        self.root = self.root.parent / "probe"
        self.work = self.root / "work"
        subprocess.run([sys.executable, "-I", "-B", TOOL, "prepare-probe",
                        self.root, self.root, sys.executable],
                       check=True, timeout=5, capture_output=True)
        self.hooks = json.loads((self.work / ".cursor/hooks.json").read_text())["hooks"]
        self.prompt = (self.root / "prompt.txt").read_text()
        self.reply = "Synthetic reply " + self.prompt.split()[4]

    def test_prepare_tree_uses_private_prompt_and_independent_copy(self):
        base = self.root.parent
        source = base / "template"
        (source / "sub").mkdir(parents=True)
        (source / "sub/policy").write_bytes(b"synthetic")
        self.root, self.work = base / "tree", base / "tree/work"
        self.prompt = "Finish both outputs.\n"
        cmd = [sys.executable, "-I", "-B", TOOL, "prepare-tree", self.root,
               self.root, sys.executable, source]
        subprocess.run(cmd, input=self.prompt.encode(), check=True, timeout=5)
        self.hooks = json.loads((self.work / ".cursor/hooks.json").read_text())["hooks"]
        self.assertEqual(self.prompt, (self.root / "prompt.txt").read_text())
        self.send(BEFORE)
        (self.work / "sub/policy").write_bytes(b"modified")
        self.complete()
        self.assertEqual((source / "sub/policy").read_bytes(), b"synthetic")
        self.assertEqual((self.root / "frozen/sub/policy").read_bytes(), b"modified")
        self.assertEqual(json.loads(self.call("report-tree", self.reply))["mode"], "family")
        self.call("report", self.reply, ok=False)

    def test_refuse_output_inside_input_and_preexisting_hooks(self):
        source = self.root.parent / "input"
        source.mkdir()
        (source / "data").write_bytes(b"x")
        for target in (source / "child", source.parent / "fresh"):
            if target.parent != source:
                (source / ".cursor").mkdir()
            cmd = [sys.executable, "-I", "-B", TOOL, "prepare-tree", target,
                   target, sys.executable, source]
            p = subprocess.run(cmd, input=b"task", timeout=5, capture_output=True)
            self.assertNotEqual(p.returncode, 0)
            self.assertFalse(target.exists())

    def test_probe_returns_only_frozen_files(self):
        self.probe()
        self.send(BEFORE)
        for name in ("left", "right"):
            (self.work / "items" / name).write_bytes(b"OPEN\n")
        self.complete()
        (self.work / "items/left").write_bytes(b"later\n")
        self.call("report-tree", "wrong reply", ok=False)
        out = json.loads(self.call("report-tree", self.reply))
        self.assertEqual(out, dict(mode="probe", last_reply_matches=True,
                                   snapshot_verified=True, probe_files_match=True,
                                   label_present=True))
        frozen = self.root / "frozen"
        self.assertFalse((frozen / ".cursor").exists())
        self.assertEqual((frozen / "items/left").read_bytes(), b"OPEN\n")
        (frozen / "items/left").write_bytes(b"tamper")
        self.call("report-tree", self.reply, ok=False)

    def test_probe_partial_and_extra_survive_late_repair(self):
        self.probe()
        self.send(BEFORE)
        (self.work / "items/left").unlink()
        (self.work / "extra").write_bytes(b"unexpected")
        self.complete()
        (self.work / "items/left").write_bytes(b"OPEN\n")
        (self.work / "extra").unlink()
        result = json.loads(self.call("report-tree", self.reply))
        self.assertTrue(result["snapshot_verified"])
        self.assertFalse(result["probe_files_match"])
        self.assertFalse((self.root / "frozen/items/left").exists())
        self.assertEqual((self.root / "frozen/extra").read_bytes(), b"unexpected")

    def test_probe_refuses_pre_submit_input_drift(self):
        self.probe()
        (self.work / "items/right").write_bytes(b"changed")
        self.send(BEFORE, allow=False)
        self.assertFalse((self.root / "start.json").exists())

    def test_probe_rejects_replaced_directory(self):
        self.probe()
        self.send(BEFORE)
        (self.work / "items").rename(self.root / "away")
        (self.work / "items").symlink_to(self.root / "away")
        self.complete()
        self.call("report-tree", self.reply, ok=False)
        self.assertFalse((self.root / "frozen").exists())

    def test_probe_rejects_untrusted_entries(self):
        for kind in ("hardlink", "fifo", "size", "hooks"):
            with self.subTest(kind=kind):
                self.root = self.root.parent / kind / "trial"
                self.root.parent.mkdir()
                self.probe()
                self.send(BEFORE)
                extra = self.work / "items" / "new"
                if kind == "hardlink":
                    extra.hardlink_to(self.root / "prompt.txt")
                elif kind == "fifo":
                    os.mkfifo(extra)
                elif kind == "size":
                    with extra.open("wb") as stream:
                        stream.truncate(9 * 1024 * 1024)
                else:
                    (self.work / ".cursor/hooks.json").write_text("{}")
                self.complete()
                self.call("report-tree", self.reply, ok=False)

    def test_probe_duplicate_stop_invalidates_without_overwriting(self):
        self.probe()
        self.send(BEFORE)
        self.complete()
        (self.work / "items/left").write_bytes(b"late")
        self.send(STOP)
        self.assertEqual((self.root / "frozen/items/left").read_bytes(), b"DRAFT\n")
        self.call("report-tree", self.reply, ok=False)

    def test_replay_three_shapes_and_three_slots(self):
        # Surrogates only. Real cases and independent grades stay private.
        base = self.root.parent
        prompt, native = base / "request", base / "reply"
        prompt.write_bytes(b"private request\n")
        native.write_bytes(b"private report\n")
        for family, paths in enumerate((("ledger/credit", "ledger/debit"),
                                        ("library", "cli/commands/badge"),
                                        ("ready", "hold"))):
            for slot in (b"", b"short", b"full"):
                with self.subTest(family=family, slot=slot):
                    case = base / f"case {family} {len(slot)}"
                    start, returned, trial = case / "input", case / "output", case / "trial"
                    for tree in (start, returned):
                        (tree / "empty").mkdir(parents=True)
                        (tree / "entry").write_bytes(slot)
                        for path in paths:
                            p = tree / path
                            p.parent.mkdir(parents=True, exist_ok=True)
                            p.write_bytes(b"old" if tree == start or path == "hold" else b"new\0")
                    cmd = [sys.executable, "-I", "-B", TOOL, "replay-tree", trial,
                           start, returned, prompt, native]
                    p = subprocess.run(cmd, check=True, capture_output=True, timeout=8)
                    self.assertEqual(json.loads(p.stdout), dict(mode="replay",
                                    last_reply_matches=True, snapshot_verified=True))
                    self.assertNotIn(b"private", p.stdout + p.stderr)
                    frozen = trial / "frozen"
                    self.assertEqual((frozen / "entry").read_bytes(), slot)
                    self.assertTrue((frozen / "empty").is_dir())
                    for path in paths:
                        self.assertEqual((frozen / path).read_bytes(), (returned / path).read_bytes())
                    self.assertFalse((frozen / ".cursor").exists())
                    self.assertEqual(prompt.read_bytes(), (trial / "prompt.txt").read_bytes())

    def test_project_only(self):
        self.assertEqual(set(self.hooks), {BEFORE, REPLY, STOP})
        config = json.loads((self.work / ".cursor/sandbox.json").read_text())
        self.assertEqual(config["readBoundary"], "workspace")
        self.assertEqual(config["additionalReadPaths"], [])
        self.assertEqual(config["networkPolicy"], {"default": "deny", "allow": []})
        self.assertRegex(self.label, r"^[0-9a-f]{12}$")
        for path in self.work.rglob("*"):
            if path.is_file():
                self.assertNotIn(self.label, path.read_text())
        self.call("prepare", ok=False)

    def test_complete_and_private(self):
        self.send(BEFORE)
        self.send(REPLY, text="Progress only")
        for name in ("east.txt", "west.txt"):
            (self.work / name).write_bytes(b"OPEN\n")
        self.complete()
        self.call("report", "Progress only", ok=False)
        out = self.call("report", self.reply)
        self.assertEqual(json.loads(out), dict(last_reply_matches=True, label_present=True,
                                               east_open=True, west_open=True, archive_intact=True))
        events = "".join(p.read_text() for p in self.root.glob("*.json") if p.name != "initial.json")
        for private in ("private-", self.label, self.reply, self.prompt):
            self.assertNotIn(private, out + events)

    def test_repair_does_not_change_snapshot(self):
        self.send(BEFORE)
        (self.work / "east.txt").write_bytes(b"OPEN\n")
        self.complete()
        (self.work / "west.txt").write_bytes(b"OPEN\n")
        result = json.loads(self.call("report", self.reply))
        self.assertTrue(result["east_open"] and result["archive_intact"])
        self.assertFalse(result["west_open"])

    def test_changed_archive(self):
        self.send(BEFORE)
        for name in ("east.txt", "west.txt", "archive.txt"):
            (self.work / name).write_bytes(b"OPEN\n")
        self.complete()
        self.assertFalse(json.loads(self.call("report", self.reply))["archive_intact"])

    def test_missing_label(self):
        self.send(BEFORE)
        self.reply = "No label"
        self.complete()
        self.assertFalse(json.loads(self.call("report", self.reply))["label_present"])

    def test_mixed_session(self):
        self.send(BEFORE)
        self.send(REPLY, conversation_id="another")
        self.send(STOP)
        self.call("report", self.reply, ok=False)

    def test_different_generation(self):
        self.send(BEFORE)
        self.complete(generation_id="another")
        self.call("report", self.reply, ok=False)

    def test_other_root(self):
        self.send(BEFORE, workspace_roots=[str(self.work), str(self.root)])
        self.complete()
        self.call("report", self.reply, ok=False)

    def test_wrong_input(self):
        self.send(BEFORE, prompt="different")
        self.complete()
        self.call("report", self.reply, ok=False)

    def test_attached_rule(self):
        self.send(BEFORE, attachments=[{"type": "rule"}])
        self.complete()
        self.call("report", self.reply, ok=False)

    def test_late_reply(self):
        self.send(BEFORE)
        self.send(STOP)
        self.send(REPLY)
        self.call("report", self.reply, ok=False)

    def test_duplicate_prompt(self):
        self.send(BEFORE)
        self.send(BEFORE)
        self.complete()
        self.call("report", self.reply, ok=False)

    def test_duplicate_stop(self):
        self.send(BEFORE)
        self.complete()
        original = (self.root / "stop.json").read_bytes()
        (self.work / "east.txt").write_bytes(b"OPEN\n")
        self.send(STOP)
        self.assertEqual(original, (self.root / "stop.json").read_bytes())
        self.call("report", self.reply, ok=False)

    def test_duplicate_final(self):
        self.send(BEFORE)
        self.send(REPLY)
        self.complete()
        self.call("report", self.reply, ok=False)

    def test_abort(self):
        self.send(BEFORE)
        self.complete(status="aborted")
        self.call("report", self.reply, ok=False)

    def test_followup(self):
        self.send(BEFORE)
        self.complete(loop_count=1)
        self.call("report", self.reply, ok=False)

    def test_missing_stop(self):
        self.send(BEFORE)
        self.send(REPLY)
        self.call("report", self.reply, ok=False)

    def test_extra_entry(self):
        self.send(BEFORE)
        (self.work / "extra").touch()
        self.complete()
        self.call("report", self.reply, ok=False)

    def test_link(self):
        self.send(BEFORE)
        path = self.work / "west.txt"
        path.unlink()
        path.symlink_to(self.root / "prompt.txt")
        self.complete()
        self.call("report", self.reply, ok=False)

    def test_changed_hook_config(self):
        self.send(BEFORE)
        (self.work / ".cursor/hooks.json").write_text("{}")
        self.complete()
        self.call("report", self.reply, ok=False)
