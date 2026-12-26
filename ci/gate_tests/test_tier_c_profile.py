"""Disposable Tier C installs and simulated task arguments. No native IDE claims.

Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).
"""
import hashlib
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

    def test_incomplete_tier_c_runtime_fails_default_and_strict_checks(self):
        self.call("git", "init", "-q")
        wrapper = self.host / "ci/adopter_task_acceptance_cmd.sh"
        wrapper.parent.mkdir()
        wrapper.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
        wrapper.chmod(0o755)
        adapter = self.host / "governance/experimental/spec_gates"
        adapter.mkdir(parents=True, exist_ok=True)
        (adapter / "policy.adopter.json").write_text("{}\n", encoding="utf-8")
        default = subprocess.run(
            ["bash", str(STACK / "check-opt-in-stack.sh")],
            cwd=self.host,
            text=True,
            capture_output=True,
            timeout=15,
        )
        strict = subprocess.run(
            ["bash", str(STACK / "check-opt-in-stack.sh"), "--strict"],
            cwd=self.host,
            text=True,
            capture_output=True,
            timeout=15,
        )
        for result in (default, strict):
            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            summary = (result.stdout + result.stderr).casefold()
            self.assertIn("incomplete", summary)
            self.assertNotIn("install usable", summary)

    def test_stale_governed_work_pin_is_reported_per_editor(self):
        pin = self.host / "vendor/superpowers/v7.1.0"
        pin.mkdir(parents=True)
        payload = pin / "PIN.md"
        payload.write_text("fixture pin\n", encoding="utf-8")
        digest = hashlib.sha256(payload.read_bytes()).hexdigest()
        (pin / "SHA256SUMS").write_text(f"{digest}  PIN.md\n", encoding="utf-8")
        stale = (
            "The pin path is `vendor/superpowers/v7.0.2/` from the project root.\n"
        )
        matching = (
            "The pin path is `vendor/superpowers/v7.1.0/` from the project root.\n"
        )
        cursor = self.host / ".cursor/skills/governed-work/SKILL.md"
        vscode = self.host / ".github/skills/governed-work/SKILL.md"
        cursor.parent.mkdir(parents=True)
        vscode.parent.mkdir(parents=True)
        cursor.write_text(stale, encoding="utf-8")
        vscode.write_text(matching, encoding="utf-8")
        cursor_stale = subprocess.run(
            ["bash", str(STACK / "check-opt-in-stack.sh")],
            cwd=self.host,
            text=True,
            capture_output=True,
            timeout=15,
        )
        self.assertIn("v7.0.2", cursor_stale.stdout)
        self.assertIn("v7.1.0", cursor_stale.stdout)
        self.assertEqual(cursor.read_text(encoding="utf-8"), stale)
        vscode.write_text(stale, encoding="utf-8")
        cursor.write_text(matching, encoding="utf-8")
        vscode_stale = subprocess.run(
            ["bash", str(STACK / "check-opt-in-stack.sh")],
            cwd=self.host,
            text=True,
            capture_output=True,
            timeout=15,
        )
        self.assertIn("VS Code governed-work skill entry points at missing vendor/superpowers/v7.0.2", vscode_stale.stdout)
        self.assertEqual(vscode.read_text(encoding="utf-8"), stale)
        cursor.write_text(matching, encoding="utf-8")
        vscode.write_text(matching, encoding="utf-8")
        matched = subprocess.run(
            ["bash", str(STACK / "check-opt-in-stack.sh")],
            cwd=self.host,
            text=True,
            capture_output=True,
            timeout=15,
        )
        self.assertNotIn("v7.0.2", matched.stdout)
        self.assertIn("governed-work skill entry", matched.stdout)

    def _verified_pin(self):
        pin = self.host / "vendor/superpowers/v7.1.0"
        pin.mkdir(parents=True)
        payload = pin / "PIN.md"
        payload.write_text("fixture pin\n", encoding="utf-8")
        digest = hashlib.sha256(payload.read_bytes()).hexdigest()
        (pin / "SHA256SUMS").write_text(f"{digest}  PIN.md\n", encoding="utf-8")
        wrapper = self.host / "ci/adopter_task_acceptance_cmd.sh"
        wrapper.parent.mkdir(exist_ok=True)
        wrapper.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
        wrapper.chmod(0o755)
        specify = self.host / ".tools/specify-venv/bin/specify"
        specify.parent.mkdir(parents=True)
        specify.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
        specify.chmod(0o755)
        gates = self.host / ".specify/gates/verify.sh"
        gates.parent.mkdir(parents=True)
        gates.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
        gates.chmod(0o755)
        return pin

    def _skill_paths(self):
        cursor = self.host / ".cursor/skills/governed-work/SKILL.md"
        vscode = self.host / ".github/skills/governed-work/SKILL.md"
        cursor.parent.mkdir(parents=True, exist_ok=True)
        vscode.parent.mkdir(parents=True, exist_ok=True)
        return cursor, vscode

    def _check(self):
        return subprocess.run(
            ["bash", str(STACK / "check-opt-in-stack.sh")],
            cwd=self.host,
            text=True,
            capture_output=True,
            timeout=15,
        )

    def test_v101_skill_identity_must_be_complete_per_editor(self):
        """Catch a first-path or path-only repair of the signed v1.0.1 skill."""
        self._verified_pin()
        cursor, vscode = self._skill_paths()
        current = (ROOT / ".cursor/skills/governed-work/SKILL.md").read_text(encoding="utf-8")
        original = (
            ROOT / "specs/017-stable-manifest-1-0-2/fixtures/governed-work-v1.0.1-SKILL.txt"
        ).read_text(encoding="utf-8")
        first_path = original.replace("vendor/superpowers/v7.0.2", "vendor/superpowers/v7.1.0", 1)
        all_paths = original.replace("vendor/superpowers/v7.0.2", "vendor/superpowers/v7.1.0")
        paths_and_version = all_paths.replace("Superpowers v7.0.2", "Superpowers v7.1.0")
        pin_line = next(line for line in current.splitlines() if "The pin is Superpowers" in line)
        old_line = next(line for line in original.splitlines() if "The pin is Superpowers" in line)
        pin_sha = pin_line.split("`")[1]
        host_note = "Host reference at commit `" + "a" * 40 + "`.\n"
        incomplete = (
            ("original", original),
            ("first-path", first_path),
            ("all-paths", all_paths),
            ("paths-and-version", paths_and_version),
            ("missing-paths", current.replace("vendor/superpowers/v7.1.0", "local")),
            ("missing-version", current.replace("Superpowers v7.1.0, ", "")),
            ("missing-commit", current.replace(f", commit `{pin_sha}`", "")),
            ("short-commit", current.replace(pin_sha, "22f0b46")),
            ("second-old-pin", current + "\n" + old_line + "\n"),
            ("second-wrong-commit", current + "\n" + pin_line.replace(pin_sha, "0" * 40) + "\n"),
        )
        for editor, target, other in (
            ("Cursor", cursor, vscode),
            ("VS Code", vscode, cursor),
        ):
            other.write_text(current, encoding="utf-8")
            ok_line = (
                "[ok] governed-work skill entry"
                if editor == "Cursor"
                else "[ok] VS Code governed-work skill entry"
            )
            missing_label = (
                "governed-work skill entry"
                if editor == "Cursor"
                else "VS Code governed-work skill entry"
            )
            for label, text in incomplete:
                with self.subTest(editor=editor, state=label):
                    target.write_text(text, encoding="utf-8")
                    result = self._check()
                    summary = result.stdout + result.stderr
                    self.assertNotEqual(result.returncode, 0, summary)
                    self.assertNotIn(ok_line, summary)
                    self.assertIn(f"[missing] {missing_label}", summary)
                    self.assertIn("incomplete", summary.casefold())
                    self.assertNotIn("install usable", summary.casefold())
                    self.assertEqual(target.read_text(encoding="utf-8"), text)
            for state, entry in (("current", current), ("unrelated-host-commit", host_note + current)):
                with self.subTest(editor=editor, state=state):
                    target.write_text(entry, encoding="utf-8")
                    matched = self._check()
                    self.assertEqual(target.read_text(encoding="utf-8"), entry)
                    self.assertEqual(matched.returncode, 0, matched.stdout + matched.stderr)
                    self.assertIn(ok_line, matched.stdout)
                    self.assertIn("install usable", matched.stdout.casefold())
                    self.assertNotIn("v7.0.2", matched.stdout)
                    self.assertNotIn("22f0b463e7a5e579904dd6211a520321035526f7", matched.stdout)

    def test_tampered_superpowers_pin_fails_default_check(self):
        """Catch a default checker that treats a failed pin checksum as usable."""
        pin = self._verified_pin()
        cursor, vscode = self._skill_paths()
        current = (ROOT / ".cursor/skills/governed-work/SKILL.md").read_text(encoding="utf-8")
        cursor.write_text(current, encoding="utf-8")
        vscode.write_text(current, encoding="utf-8")
        intact = self._check()
        self.assertEqual(intact.returncode, 0, intact.stdout + intact.stderr)
        self.assertIn("Superpowers SHA256SUMS verify", intact.stdout)
        self.assertIn("install usable", intact.stdout.casefold())
        payload = pin / "PIN.md"
        payload.write_text("tampered pin\n", encoding="utf-8")
        broken = self._check()
        summary = broken.stdout + broken.stderr
        self.assertNotEqual(broken.returncode, 0, summary)
        self.assertIn("[missing] Superpowers SHA256SUMS failed", summary)
        self.assertNotIn("[gap] Superpowers SHA256SUMS failed", summary)
        self.assertIn("incomplete", summary.casefold())
        self.assertNotIn("install usable", summary.casefold())
        (pin / "SHA256SUMS").unlink()
        missing = self._check()
        self.assertEqual(missing.returncode, 1, missing.stdout + missing.stderr)
        self.assertIn("[missing] no SHA256SUMS", missing.stdout)
