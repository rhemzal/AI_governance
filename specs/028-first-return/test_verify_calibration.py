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

    def publish(self, body, trial="CAL1"):
        self.path.write_text(f"# Example\n\n## 028-{trial} result\n\n{body}\n\n"
                             "## 028-T2-R4 result\n\nR4 starts = 0\nDecision = HOLD\n")
        self.git("add", "specs")
        self.git("commit", "-qm", "offline control")
        for ref in (BRANCH, PULL):
            self.git("update-ref", ref, "HEAD")
        return self.git("rev-parse", "HEAD")

    def check(self, stage="result", ok=False, trial="CAL1"):
        result = subprocess.run([sys.executable, "-I", "-B", CHECK, stage, self.source] +
                                (["--trial", trial] if trial != "CAL1" else []),
                                cwd=self.root, env=self.env, text=True, timeout=8,
                                capture_output=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        if ok:
            self.assertIn(f"/blob/{self.git('rev-parse', 'HEAD')}/", result.stdout)
            self.assertTrue(result.stdout.strip().endswith(f"#028-{trial.lower()}-result"))
        else:
            self.assertIn("UNCONFIRMED", result.stderr)

    def cal6(self):
        self.source = self.publish("PENDING", "CAL6")
        return f"Source = {self.source}"

    def test_cal6_publication_requires_its_own_chain(self):
        source = self.cal6()
        self.check("pending", True, "CAL6")
        self.check("pending")
        reservation = self.publish(f"{RESERVED}\n{source}", "CAL6")
        self.check("reserved", True, "CAL6")
        body = PROPOSAL.replace("CAL1", "CAL6")
        self.publish(f"{body}\n{source}\nReservation = {reservation}", "CAL6")
        self.check(ok=True, trial="CAL6")
        self.check()

    def test_cal6_no_repeat_needed(self):
        source = self.cal6()
        body = ZERO.replace("CAL1", "CAL6")
        self.publish(f"{body}\n{source}\nReservation = NONE", "CAL6")
        self.check(ok=True, trial="CAL6")

    def test_cal6_stop_after_reservation(self):
        source = self.cal6()
        reservation = self.publish(f"{RESERVED}\n{source}", "CAL6")
        body = ZERO.replace("CAL1", "CAL6").replace("= 0", "= UNKNOWN")
        self.publish(f"{body}\n{source}\nReservation = {reservation}", "CAL6")
        self.check(ok=True, trial="CAL6")

    def test_cal6_stale_source(self):
        self.cal6()
        self.publish(f"{RESERVED}\nSource = {'0' * 40}", "CAL6")
        self.check("reserved", trial="CAL6")

    def test_cal6_wrong_reservation(self):
        source = self.cal6()
        self.publish(f"{RESERVED}\n{source}", "CAL6")
        body = PROPOSAL.replace("CAL1", "CAL6")
        self.publish(f"{body}\n{source}\nReservation = {self.source}", "CAL6")
        self.check(trial="CAL6")

    def test_cal6_unknown_transfer_is_hold(self):
        source = self.cal6()
        reservation = self.publish(f"{RESERVED}\n{source}", "CAL6")
        body = PROPOSAL.replace("CAL1", "CAL6").replace("Transfer = PASS", "Transfer = UNKNOWN")
        self.publish(f"{body}\n{source}\nReservation = {reservation}", "CAL6")
        self.check(trial="CAL6")

    def test_cal7_requires_rehearsal_and_its_own_chain(self):
        self.source = self.publish("PENDING", "CAL7")
        self.check("pending", True, "CAL7")
        self.check("pending", trial="CAL6")
        source = f"Source = {self.source}"
        reserved = f"{RESERVED}\n{source}\nRehearsal = PASS"
        reservation = self.publish(reserved, "CAL7")
        self.check("reserved", True, "CAL7")
        body = PROPOSAL.replace("CAL1", "CAL7")
        self.publish(f"{body}\n{source}\nReservation = {reservation}", "CAL7")
        self.check(ok=True, trial="CAL7")

    def test_cal7_missing_rehearsal(self):
        self.source = self.publish("PENDING", "CAL7")
        self.publish(f"{RESERVED}\nSource = {self.source}", "CAL7")
        self.check("reserved", trial="CAL7")

    def test_cal7_private_transfer_blocked(self):
        self.source = self.publish("PENDING", "CAL7")
        body = ZERO.replace("CAL1", "CAL7")
        self.publish(f"{body}\nSource = {self.source}\nReservation = NONE", "CAL7")
        self.check(ok=True, trial="CAL7")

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
