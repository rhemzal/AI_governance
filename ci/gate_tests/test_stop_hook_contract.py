"""Contract of the experimental Cursor stop script. Not a native host dispatch.

Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).
Python standard library and Bash. The project root is a temp directory, so the
real verify.sh is not executed.
"""

import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
STOP = ROOT / ".cursor/hooks/kit-verify-stop.sh"


class StopHookContract(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "project"
        self.root.mkdir()

    def verify(self, code):
        path = self.root / ".specify/gates/verify.sh"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"#!/bin/sh\nprintf '%s\\n' 'verifier-said'\nexit {code}\n")
        path.chmod(0o755)

    def run_stop(self, stdin="{}", extra_env=None):
        env = os.environ.copy()
        env["CURSOR_PROJECT_DIR"] = str(self.root)
        env.pop("CLAUDE_PROJECT_DIR", None)
        if extra_env:
            env.update(extra_env)
        return subprocess.run(
            ["bash", str(STOP)],
            input=stdin,
            capture_output=True,
            text=True,
            timeout=15,
            env=env,
            cwd=self.root,
        )

    def payload(self, result):
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_missing_or_other_verify_exit_asks_once_for_unverified(self):
        missing = self.run_stop()
        notice = self.payload(missing)["followup_message"]
        self.assertIn("UNVERIFIED", notice)
        self.assertIn("verify.sh missing", notice)
        self.assertIn("asking for an unverified report", missing.stderr)
        again = self.run_stop('{"loop_count": 1}')
        self.assertEqual(self.payload(again), {})
        self.assertIn("allowing stop after the unverified notice", again.stderr)
        self.verify(1)
        other = self.run_stop()
        message = self.payload(other)["followup_message"]
        self.assertIn("UNVERIFIED", message)
        self.assertIn("verifier exit 1", message)
        self.assertIn("could not run", other.stderr)

    def test_passing_verify_allows_stop(self):
        self.verify(0)
        result = self.run_stop('{"loop_count": 0}')
        self.assertEqual(self.payload(result), {})

    def test_agent_lock_skip_exit_zero_asks_unverified_once(self):
        """Agent lock-skip exits 0 by design; Stop must not treat that as pass.

        Concurrent verify.sh --boundary agent runs print
        'skipped: the gate run of pid …' and exit 0 so Stop does not wait.
        Mapping that to allow falsely clears completion gates.
        """
        path = self.root / ".specify/gates/verify.sh"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            "#!/bin/sh\n"
            "printf '%s\\n' "
            "'gates: skipped: the gate run of pid 9 (agent) is in progress; "
            "deferred: assigned-plans, parity'\n"
            "exit 0\n"
        )
        path.chmod(0o755)
        (self.root / ".specify/gates/policy.json").write_text(
            '{"hooks":{"verify-quality":{"gates":{}}}}\n', encoding="utf-8"
        )
        marker = self.root / ".cursor/hooks/record-stop-invocations"
        marker.parent.mkdir(parents=True, exist_ok=True)
        marker.write_text("", encoding="utf-8")

        first = self.run_stop('{"loop_count": 0}', extra_env={"KIT_STOP_LOCK_WAIT_S": "1"})
        notice = self.payload(first)["followup_message"]
        self.assertIn("UNVERIFIED", notice)
        self.assertRegex(notice, re.compile(r"lock|deferred|in progress", re.I))
        self.assertIn("asking for an unverified report", first.stderr)

        log = self.root / ".cursor/hooks/stop-invocations.jsonl"
        self.assertTrue(log.is_file(), "recorder marker should produce a JSONL row")
        row = json.loads(log.read_text(encoding="utf-8").strip().splitlines()[-1])
        self.assertEqual(row["decision"], "followup")
        self.assertTrue(row.get("lock_skipped"))
        self.assertEqual(row.get("detail"), "lock-skipped")
        self.assertRegex(row.get("policy_sha256") or "", r"^[0-9a-f]{64}$")

        again = self.run_stop('{"loop_count": 1}', extra_env={"KIT_STOP_LOCK_WAIT_S": "1"})
        self.assertEqual(self.payload(again), {})
        self.assertIn("allowing stop after the unverified notice", again.stderr)

    def test_agent_lock_skip_waits_then_evaluates_when_the_holder_finishes(self):
        """A concurrent Stop must wait for the other gate run and then evaluate.

        Immediate lock-skip is not a completed check. After the holder exits,
        Stop has to run verify.sh for real instead of reporting deferred.
        """
        path = self.root / ".specify/gates/verify.sh"
        path.parent.mkdir(parents=True, exist_ok=True)
        counter = self.root / "verify-calls"
        path.write_text(
            "#!/bin/sh\n"
            f"n=0\n"
            f"if [ -f '{counter}' ]; then n=$(cat '{counter}'); fi\n"
            "n=$((n + 1))\n"
            f"printf '%s\\n' \"$n\" > '{counter}'\n"
            "if [ \"$n\" -eq 1 ]; then\n"
            "  printf '%s\\n' "
            "'gates: skipped: the gate run of pid 9 (agent) is in progress; "
            "deferred: assigned-plans, parity'\n"
            "  exit 0\n"
            "fi\n"
            "printf '%s\\n' 'evaluated-after-wait'\n"
            "exit 0\n"
        )
        path.chmod(0o755)

        result = self.run_stop('{"loop_count": 0}', extra_env={"KIT_STOP_LOCK_WAIT_S": "2"})
        self.assertEqual(self.payload(result), {})
        self.assertEqual(counter.read_text(encoding="utf-8").strip(), "2")
        self.assertNotIn("UNVERIFIED", result.stdout)
        self.assertNotIn("asking for an unverified report", result.stderr)

    def test_followup_keeps_only_the_tail(self):
        path = self.root / ".specify/gates/verify.sh"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            "#!/bin/sh\n"
            "printf 'START-'\n"
            "i=0\n"
            "while [ \"$i\" -lt 7000 ]; do printf 'A'; i=$((i + 1)); done\n"
            "printf 'END-MARKER\\n'\n"
            "exit 2\n"
        )
        path.chmod(0o755)
        message = self.payload(self.run_stop())["followup_message"]
        self.assertLessEqual(len(message), 6000)
        self.assertIn("END-MARKER", message)
        self.assertIn("Quality gate failed", message)
        self.assertNotIn("START-", message)

    def test_verifier_does_not_inherit_project_dir(self):
        path = self.root / ".specify/gates/verify.sh"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            "#!/bin/sh\n"
            "printf 'CLAUDE=%s\\n' \"${CLAUDE_PROJECT_DIR-<unset>}\"\n"
            "printf 'CURSOR=%s\\n' \"${CURSOR_PROJECT_DIR-<unset>}\"\n"
            "exit 2\n"
        )
        path.chmod(0o755)
        env = os.environ.copy()
        env["CURSOR_PROJECT_DIR"] = str(self.root)
        env["CLAUDE_PROJECT_DIR"] = "/tmp/other-project"
        result = subprocess.run(
            ["bash", str(STOP)],
            input="{}",
            capture_output=True,
            text=True,
            timeout=15,
            env=env,
            cwd=self.root,
        )
        message = self.payload(result)["followup_message"]
        self.assertIn("CLAUDE=<unset>", message)
        self.assertIn("CURSOR=<unset>", message)

    def test_verify_exit_two_asks_for_a_followup(self):
        self.verify(2)
        result = self.run_stop()
        message = self.payload(result)["followup_message"]
        self.assertIn("Quality gate failed", message)
        self.assertIn("verifier-said", message)

    def test_stop_hook_active_allows_stop_before_verify(self):
        self.verify(2)
        result = self.run_stop('{"stop_hook_active": true}')
        self.assertEqual(self.payload(result), {})
        self.assertIn("stop_hook_active", result.stderr)
