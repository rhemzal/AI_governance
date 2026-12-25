import json
from pathlib import Path
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
ADAPTER = ROOT / ".cursor/hooks/kit_pre_tool_use.py"
INSTALLER = ROOT / "governance/experimental/spec_gates/install-cursor-adapter.py"


class CursorPreToolUseAdapterTests(unittest.TestCase):
    def test_native_config_is_fail_closed_and_keeps_claude_hooks(self):
        cursor = json.loads((ROOT / ".cursor/hooks.json").read_text(encoding="utf-8"))
        entries = cursor["hooks"].get("preToolUse", [])
        self.assertEqual(len(entries), 2)
        self.assertEqual(
            {entry["matcher"] for entry in entries},
            {"Write|Edit", "Bash|Shell"},
        )
        self.assertTrue(all(entry["failClosed"] for entry in entries))
        self.assertTrue(all("kit_pre_tool_use.py" in entry["command"] for entry in entries))

        claude = json.loads((ROOT / ".claude/settings.json").read_text(encoding="utf-8"))
        self.assertEqual(len(claude["hooks"]["PreToolUse"]), 2)

    def test_adapter_installer_preserves_host_hooks_and_is_idempotent(self):
        host_hooks = {"version": 1, "hooks": {"stop": [{"command": "host-stop"}]}}
        host_config = self.root / ".cursor/hooks.json"
        host_config.parent.mkdir(parents=True)
        host_config.write_text(json.dumps(host_hooks), encoding="utf-8")
        command = [
            "python3",
            str(INSTALLER),
            "--source",
            str(ROOT),
            "--root",
            str(self.root),
        ]

        installed = subprocess.run(command, capture_output=True, text=True, timeout=10)
        self.assertEqual(installed.returncode, 0, installed.stdout + installed.stderr)
        adapter = self.root / ".cursor/hooks/kit_pre_tool_use.py"
        self.assertTrue(adapter.is_file())
        hooks = json.loads(host_config.read_text(encoding="utf-8"))["hooks"]
        self.assertIn(host_hooks["hooks"]["stop"][0], hooks["stop"])
        self.assertEqual(
            sum(entry.get("command") == ".cursor/hooks/kit-verify-stop.sh"
                for entry in hooks["stop"]),
            1,
        )
        self.assertEqual(len(hooks["preToolUse"]), 2)
        first_install = host_config.read_bytes()

        rerun = subprocess.run(command, capture_output=True, text=True, timeout=10)
        self.assertEqual(rerun.returncode, 0, rerun.stdout + rerun.stderr)
        self.assertEqual(host_config.read_bytes(), first_install)

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.hooks = self.root / ".claude/hooks/gates"
        self.hooks.mkdir(parents=True)

    def tearDown(self):
        self.temp.cleanup()

    def write_hook(self, name, stdout="", stderr="", exit_code=0):
        hook = self.hooks / name
        hook.write_text(
            "#!/bin/sh\n"
            f"printf '%s' {json.dumps(stdout)}\n"
            f"printf '%s' {json.dumps(stderr)} >&2\n"
            f"exit {exit_code}\n",
            encoding="utf-8",
        )
        return hook

    def invoke(self, kind, event):
        return subprocess.run(
            ["python3", str(ADAPTER), "--kind", kind],
            cwd=self.root,
            input=json.dumps(event),
            capture_output=True,
            text=True,
            timeout=10,
        )

    def test_preserves_ask_in_cursor_permission_format(self):
        self.write_hook(
            "protect-files.sh",
            stdout=(
                '{"hookSpecificOutput":{"hookEventName":"PreToolUse",'
                '"permissionDecision":"ask",'
                '"permissionDecisionReason":"review protected write"}}'
            ),
        )
        result = self.invoke(
            "files",
            {
                "toolName": "Write",
                "toolInput": {"file_path": "governance/LOCAL_OVERLAY.md"},
                "cwd": str(self.root),
                "workspaceRoot": str(self.root),
            },
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        decision = json.loads(result.stdout)
        self.assertEqual(decision["permission"], "ask")
        self.assertEqual(decision["user_message"], "review protected write")

    def test_deny_wins_over_ask_for_shell_checks(self):
        self.write_hook(
            "validate-bash.sh",
            stdout=(
                '{"hookSpecificOutput":{"hookEventName":"PreToolUse",'
                '"permissionDecision":"ask",'
                '"permissionDecisionReason":"review shell command"}}'
            ),
        )
        self.write_hook("validate-pr.sh", stderr="blocked PR command", exit_code=2)
        result = self.invoke(
            "shell",
            {
                "toolName": "Shell",
                "toolInput": {"command": "gh pr create"},
                "cwd": str(self.root),
                "workspaceRoot": str(self.root),
            },
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        decision = json.loads(result.stdout)
        self.assertEqual(decision["permission"], "deny")
        self.assertIn("blocked PR command", decision["user_message"])

    def test_unopinionated_pass_does_not_override_host_permissions(self):
        self.write_hook("protect-files.sh")
        result = self.invoke(
            "files",
            {
                "toolName": "Edit",
                "toolInput": {"file_path": "src/example.py"},
                "cwd": str(self.root),
                "workspaceRoot": str(self.root),
            },
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("permission", json.loads(result.stdout))
        self.assertTrue(json.loads(result.stdout)["continue"])

    def test_hook_failure_is_an_explicit_deny(self):
        self.write_hook("protect-files.sh", stderr="unexpected hook failure", exit_code=1)
        result = self.invoke(
            "files",
            {
                "toolName": "Write",
                "toolInput": {"file_path": "src/example.py"},
                "cwd": str(self.root),
                "workspaceRoot": str(self.root),
            },
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        decision = json.loads(result.stdout)
        self.assertEqual(decision["permission"], "deny")
        self.assertIn("unexpected hook failure", decision["user_message"])


if __name__ == "__main__":
    unittest.main()
