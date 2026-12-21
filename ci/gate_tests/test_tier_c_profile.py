"""Disposable Tier C installs and simulated task arguments. No native IDE claims.

Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).
"""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
REL = Path("governance/experimental/spec_gates")
STACK = ROOT / REL


class TierCProfile(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.host = Path(folder.name)
        self.helper = self.host / REL / "ide_profile.py"
        self.helper.parent.mkdir(parents=True)
        shutil.copyfile(STACK / self.helper.name, self.helper)
        self.tasks = self.host / ".vscode/tasks.json"

    def call(self, *args, rc=0):
        proc = subprocess.run(args, cwd=self.host, text=True, capture_output=True, timeout=15)
        self.assertEqual(proc.returncode, rc, proc.stdout + proc.stderr)
        return proc.stdout + proc.stderr

    def profile(self, *args, rc=0):
        return self.call(sys.executable, "-I", "-B", self.helper, *args, rc=rc)

    def test_same_task_rechecks_every_window_without_saving_settings(self):
        self.profile("--install-task")
        before = self.tasks.read_bytes()
        task, = json.loads(before)["tasks"]
        self.assertEqual(task["type"], "process")
        self.assertEqual(task["runOptions"], {"reevaluateOnRerun": True})
        self.assertEqual(task, json.loads(self.profile("--print-task")))
        self.assertEqual(task["options"]["cwd"], "${workspaceFolder}")
        self.assertIn("manual task present", self.profile("--install-task"))
        for hooks, advanced, rc, h, a in (
            ("true", "true", 0, "ON", "ON"),
            ("false", "true", 1, "OFF", "ON"),
            ("true", "false", 0, "ON", "OFF"),
            ("unresolved", "unknown", 2, "UNKNOWN", "UNKNOWN"),
        ):
            with self.subTest(hooks=hooks, advanced=advanced):
                argv = [arg.replace("${config:chat.useHooks}", hooks).replace(
                    "${config:chat.autopilot.advanced.enabled}", advanced) for arg in task["args"]]
                out = self.call(task["command"], *argv, rc=rc)
                self.assertIn("chat.useHooks = " + h, out)
                self.assertIn("chat.autopilot.advanced.enabled = " + a, out)
                self.assertIn("Confirm Copilot target", out)
        self.assertEqual(self.tasks.read_bytes(), before)
        self.assertEqual(list(self.tasks.parent.iterdir()), [self.tasks])
        self.assertIn("chat.useHooks = UNKNOWN", self.profile(rc=2))
        self.tasks.write_text(json.dumps({"tasks": [task, {"label": task["label"]}]}))
        self.assertIn("review integration", self.profile("--check-task"))

    def test_history_does_not_confirm_current_dispatch_or_settings(self):
        hooks = self.host / ".github/hooks"
        hooks.mkdir(parents=True)
        (hooks / "stop-invocations.jsonl").write_text('{"decision":"allow"}\n')
        out = self.call("bash", STACK / "check-opt-in-stack.sh")
        self.assertIn("current profile dispatch is unverified", out)
        self.assertIn("Current window settings UNKNOWN", out)
        self.assertIn("Rerun after switching profiles", out)
        self.assertFalse(self.tasks.exists())

    def test_preserve_host_tasks_and_links(self):
        self.tasks.parent.mkdir()
        original = b'{"version":"2.0.0","tasks":[{"label":"host"}]}\n'
        self.tasks.write_bytes(original)
        self.assertIn("review integration", self.profile("--install-task"))
        self.assertEqual(self.tasks.read_bytes(), original)
        self.tasks.unlink()
        elsewhere = self.host / "outside"
        elsewhere.mkdir()
        self.tasks.symlink_to(elsewhere / "tasks.json")
        self.assertIn("linked task path", self.profile("--install-task"))
        self.tasks.unlink()
        self.tasks.parent.rmdir()
        self.tasks.parent.symlink_to(elsewhere, target_is_directory=True)
        self.assertIn("linked task path", self.profile("--install-task"))
        self.assertEqual(list(elsewhere.iterdir()), [])

    def test_old_copilot_route_gets_one_profile_reminder(self):
        instructions = self.host / ".github/copilot-instructions.md"
        instructions.parent.mkdir()
        original = b"HOST\n<!-- AI Governance Tier C route -->\n"
        instructions.write_bytes(original)
        for _ in range(2):
            self.call(sys.executable, STACK / "install-vscode-adapter.py",
                      "--source", ROOT, "--root", self.host)
        self.assertTrue(instructions.read_bytes().startswith(original))
        self.assertEqual(instructions.read_text().count("Tier C route"), 1)
        self.assertEqual(instructions.read_text().count("Tier C profile"), 1)
        self.assertIn("Tier C - check current Copilot settings", instructions.read_text())

    def test_conflicting_layout_refused_before_any_host_write(self):
        self.call("git", "init", "-q")
        lower = self.host / "vendor/ai_governance"
        lower.mkdir(parents=True)
        (lower / "keep").write_text("untouched")
        out = self.call("bash", STACK / "install-opt-in-stack.sh", "--bootstrap", rc=1)
        self.assertIn("Conflicting kit layout", out)
        self.assertEqual((lower / "keep").read_text(), "untouched")
        self.assertEqual(list(lower.parent.iterdir()), [lower])
        self.assertFalse((self.host / "scripts").exists())
        self.assertIn("snapshot layout requires review", self.call("bash", STACK / "check-opt-in-stack.sh"))

    def test_empty_gitlink_is_not_a_snapshot_even_with_canonical_case(self):
        self.call("git", "init", "-q")
        sha = self.call("git", "-C", ROOT, "rev-parse", "HEAD").strip()
        for spelling in ("vendor/AI_governance", "vendor/ai_governance"):
            self.call("git", "update-index", "--add", "--cacheinfo", "160000", sha, spelling)
            out = self.call("bash", STACK / "install-opt-in-stack.sh", "--stack-only", rc=1)
            self.assertIn("Kit submodule detected", out)
            self.assertFalse((self.host / "vendor").exists())
            self.assertFalse((self.host / "scripts").exists())
            self.call("git", "update-index", "--force-remove", spelling)
        self.call(sys.executable, STACK / "preserve_host_stack.py", "check-snapshot")
