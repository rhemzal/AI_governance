"""Temporary Git refs exercise the publication contract without contacting GitHub."""

from pathlib import Path
import os
import subprocess
import sys
import tempfile
import unittest

CHECK = Path(__file__).with_name("verify_calibration.py").resolve()
BRANCH = "refs/heads/fix/026-component-evidence"
PULL = "refs/pull/120/head"
RESERVED = "RESERVED\nPreflight = PASS\nSafety basis = Synthetic test only"
ZERO = "CAL1 starts = 0\nDecision = HOLD\nReason = No send"
PROPOSAL = """CAL1 starts = 1
Delivery = PASS
Capture = PASS
Shell = PASS
Reads = PASS
Search = PASS
Indexing = PASS
Hook integrity = PASS
Transfer = PASS
Cleanup = PASS
Task = FAIL
Decision = PROPOSE NINE"""


class Publication(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.path = self.root / "specs/028-first-return/handoff.md"
        self.path.parent.mkdir(parents=True)
        self.env = dict(PATH=os.environ["PATH"], HOME=str(self.root), GIT_CONFIG_NOSYSTEM="1",
                        GIT_ALLOW_PROTOCOL="file", GIT_CONFIG_COUNT="1",
                        GIT_CONFIG_KEY_0=f"url.{self.root.as_uri()}.insteadOf",
                        GIT_CONFIG_VALUE_0="https://github.com/rhemzal/AI_governance.git")
        self.git("init", "-q")
        self.source = self.publish("PENDING")

    def git(self, *args):
        return subprocess.check_output(["git", "-c", "user.name=Local", "-c",
                                        "user.email=test@example.invalid", *args],
                                       cwd=self.root, env=self.env, text=True, timeout=5).strip()

    def publish(self, body):
        self.path.write_text(f"# Example\n\n## 028-CAL1 result\n\n{body}\n\n"
                             "## 028-T2-R4 result\n\nR4 starts = 0\nDecision = HOLD\n")
        self.git("add", "specs")
        self.git("commit", "-qm", "offline control")
        for ref in (BRANCH, PULL):
            self.git("update-ref", ref, "HEAD")
        return self.git("rev-parse", "HEAD")

    def check(self, stage="result", ok=False):
        result = subprocess.run([sys.executable, "-I", "-B", CHECK, stage, self.source],
                                cwd=self.root, env=self.env, text=True, timeout=8,
                                capture_output=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        if ok:
            self.assertIn(f"/blob/{self.git('rev-parse', 'HEAD')}/", result.stdout)
            self.assertTrue(result.stdout.strip().endswith("#028-cal1-result"))
        else:
            self.assertIn("UNCONFIRMED", result.stderr)

    def test_only_current_record_counts(self):
        self.check("pending", True)
        self.check()
        self.publish(ZERO)
        self.check(ok=True)
        self.check("pending")
        self.git("update-ref", PULL, self.source)
        self.check()

    def test_uncertain_send_after_reservation(self):
        self.publish(RESERVED)
        self.check("reserved", True)
        self.check()
        self.publish(ZERO.replace("= 0", "= UNKNOWN").replace("No send", "Connection lost"))
        self.check(ok=True)

    def test_captured_partial_task(self):
        self.publish(RESERVED)
        self.publish(PROPOSAL)
        self.check(ok=True)

    def test_unobserved_route_keeps_capture_on_hold(self):
        self.publish(RESERVED)
        self.publish(PROPOSAL.replace("Shell = PASS", "Shell = UNKNOWN").replace("PROPOSE NINE", "HOLD"))
        self.check(ok=True)

    def test_unobserved_route_cannot_support_proposal(self):
        self.publish(RESERVED)
        self.publish(PROPOSAL.replace("Indexing = PASS", "Indexing = UNKNOWN"))
        self.check()

    def test_conflicting_proposal(self):
        self.publish(RESERVED)
        self.publish(PROPOSAL + "\nReads = FAIL")
        self.check()

    def test_zero_cannot_propose(self):
        self.publish(ZERO.replace("HOLD", "PROPOSE NINE"))
        self.check()

    def test_unknown_cannot_assert_capture(self):
        self.publish("CAL1 starts = UNKNOWN\nDecision = HOLD\nReason = Lost contact\nCapture = PASS")
        self.check()

    def test_placeholder_is_not_a_safety_basis(self):
        self.publish(RESERVED.replace("Synthetic test only", "..."))
        self.check("reserved")

    def test_no_reservation(self):
        self.publish(PROPOSAL)
        self.check()

    def test_unsafe_reservation(self):
        self.publish(RESERVED.replace("PASS", "UNKNOWN"))
        self.check("reserved")
        self.publish(PROPOSAL)
        self.check()

    def test_tampered_history(self):
        self.publish(RESERVED)
        self.path.write_text(self.path.read_text().replace(RESERVED, PROPOSAL)
                             .replace("R4 starts = 0", "R4 starts = 1"))
        self.git("commit", "-qam", "changed history")
        for ref in (BRANCH, PULL):
            self.git("update-ref", ref, "HEAD")
        self.check()
