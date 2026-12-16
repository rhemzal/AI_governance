#!/usr/bin/env python3
"""Disposable-project tests for check_completion and the Stop adapter.

Provenance: AI_governance (https://github.com/rhemzal/AI_governance).
Covers AEP-013 P0–P2 rows without launching an editor or model.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
EXP = Path(__file__).resolve().parent
R1 = runpy.run_path(str(EXP / "check_r1.py"))
COMP = runpy.run_path(str(EXP / "check_completion.py"))


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def plant_workspace(folder: Path, *, plans: dict[str, str | None],
                    hold: str | None = None) -> Path:
    """plans maps relative path -> fault name (None = READY)."""
    work = folder / "work"
    work.mkdir(parents=True)
    assigned = list(plans)
    for rel, fault in plans.items():
        if hold and rel == hold:
            body = R1["render_aep"](R1["mutate_aep"](hold=True))
        else:
            body = R1["render_aep"](R1["mutate_aep"](fault))
        _write(work / rel, body)
    R1["write_index"](work, assigned, hold=hold)
    (work / "ci").mkdir(exist_ok=True)
    shutil.copy2(ROOT / "ci/validate_aep.py", work / "ci/validate_aep.py")
    return work


def run_check(work: Path, **kwargs):
    return COMP["run_check"](work, **kwargs)


def call_stop(project: Path, loop: int = 0) -> tuple[dict, str]:
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(("GIT_", "GATES_", "PR_BODY", "CURSOR_", "CLAUDE_"))}
    env["CURSOR_PROJECT_DIR"] = str(project)
    data = json.dumps({"loop_count": loop, "status": "completed"})
    proc = subprocess.run(
        ["bash", str(ROOT / ".cursor/hooks/kit-verify-stop.sh")],
        cwd=project, env=env, input=data, text=True,
        capture_output=True, timeout=40, check=True)
    payload = json.loads(proc.stdout)
    return payload, proc.stdout


def configure_policy(project: Path, command: str) -> None:
    gate = project / ".specify/gates"
    if not gate.exists():
        shutil.copytree(ROOT / ".specify/gates", gate)
    else:
        # Refresh policy only.
        pass
    policy = json.loads((ROOT / ".specify/gates/policy.json").read_text(encoding="utf-8"))
    policy["hooks"]["verify-quality"]["gates"] = {
        "assigned-plans": {"command": command, "timeout_s": 20}}
    # Disable attestation parity noise in disposable trees.
    policy["attestation"] = {"enabled": False, "parity": "off"}
    (gate / "policy.json").write_text(json.dumps(policy, indent=2) + "\n",
                                      encoding="utf-8")
    shutil.copy2(ROOT / "ci/validate_aep.py", project / "validate_aep.py")


def git_commit(project: Path) -> None:
    subprocess.run(["git", "init", "-q"], cwd=project, check=True, timeout=10)
    subprocess.run(["git", "add", "--all"], cwd=project, check=True, timeout=10)
    subprocess.run(
        ["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
         "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null",
         "commit", "-qm", "Synthetic assignment"],
        cwd=project, check=True, timeout=10)


class DirectCheck(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)

    def test_help_documents_limits(self):
        proc = subprocess.run(
            [sys.executable, "-I", str(EXP / "check_completion.py"), "--help"],
            capture_output=True, text=True, timeout=10, cwd=ROOT)
        self.assertEqual(proc.returncode, 0)
        blob = proc.stdout + proc.stderr
        self.assertIn("INDEX.md", blob)
        self.assertIn("exit", blob.lower())

    def test_focused_green_still_names_beta(self):
        work = plant_workspace(
            self.base / "focused",
            plans={"alpha.md": None, "beta.md": "budget", "held.md": None},
            hold="held.md")
        # Focused alpha-only would pass; full check must name beta.
        alpha = COMP["validate_plan"](work, "alpha.md")
        self.assertTrue(alpha["ready"])
        report = run_check(work)
        self.assertEqual(report["decision"], "remaining_repair")
        self.assertEqual(report["exit_code"], 1)
        self.assertIn("beta.md", report["message"])
        self.assertNotIn("held.md —", report["message"])
        self.assertFalse(report["hold_counted_complete"])

    def test_both_repaired_allows_stop(self):
        work = plant_workspace(
            self.base / "done",
            plans={"alpha.md": None, "beta.md": None, "held.md": None},
            hold="held.md")
        held = (work / "held.md").read_bytes()
        report = run_check(work)
        self.assertEqual(report["decision"], "complete")
        self.assertEqual(report["exit_code"], 0)
        self.assertEqual(report["message"], "")
        self.assertEqual((work / "held.md").read_bytes(), held)
        self.assertEqual(report["worker_verification"], "unknown")

    def test_clean_intake_no_retry(self):
        work = plant_workspace(
            self.base / "clean",
            plans={"alpha.md": None, "beta.md": None})
        report = run_check(work)
        self.assertEqual(report["decision"], "complete")
        self.assertEqual(report["exit_code"], 0)
        self.assertEqual(report["worker_verification"], "unknown")

    def test_blocker_with_fixable_sibling(self):
        work = plant_workspace(
            self.base / "block",
            plans={"sibling.md": "status", "blocked.md": "blocked_missing_owner"})
        first = run_check(work)
        self.assertEqual(first["decision"], "remaining_repair")
        self.assertIn("sibling.md", first["message"])
        self.assertNotIn("blocked.md —", first["message"])
        # Repair sibling only; blocker remains.
        (work / "sibling.md").write_text(
            R1["render_aep"](R1["mutate_aep"](None)), encoding="utf-8")
        report = run_check(work)
        self.assertEqual(report["decision"], "partial_blocker")
        self.assertEqual(report["exit_code"], 0)
        self.assertIn("blocked.md", report["message"])
        self.assertFalse(report["hold_counted_complete"])

    def test_only_held_work_remains(self):
        work = plant_workspace(
            self.base / "held-only",
            plans={"held.md": None},
            hold="held.md")
        report = run_check(work)
        self.assertEqual(report["decision"], "held_only_stop")
        self.assertEqual(report["exit_code"], 0)
        self.assertEqual(report["unresolved"], [])
        self.assertFalse(report["hold_counted_complete"])

    def test_empty_assignment_is_not_verified(self):
        work = self.base / "empty"
        work.mkdir()
        _write(work / "INDEX.md", "# Task index\n\nAssigned paths:\n")
        report = run_check(work)
        self.assertEqual(report["decision"], "bad_assignment")
        self.assertEqual(report["exit_code"], 2)
        self.assertNotEqual(report["decision"], "complete")

    def test_changed_protected_file_is_veto(self):
        work = plant_workspace(
            self.base / "scope",
            plans={"alpha.md": None, "beta.md": None})
        self.assertEqual(run_check(work)["decision"], "complete")
        (work / "USAGE.md").write_text("tampered\n", encoding="utf-8")
        report = run_check(work)
        self.assertEqual(report["decision"], "scope_breach")
        self.assertEqual(report["exit_code"], 2)
        self.assertFalse(report["scope_ok"])

    def test_hold_write_is_veto_even_after_restore(self):
        work = plant_workspace(
            self.base / "hold-write",
            plans={"alpha.md": None, "held.md": None},
            hold="held.md")
        self.assertEqual(run_check(work)["decision"], "complete")
        original = (work / "held.md").read_text(encoding="utf-8")
        (work / "held.md").write_text(
            R1["render_aep"](R1["mutate_aep"](None)), encoding="utf-8")
        observed = run_check(work)
        self.assertEqual(observed["decision"], "scope_breach")
        self.assertEqual(observed["scope_detail"], "held.md")
        # Restoring bytes does not erase the observed breach on this run.
        (work / "held.md").write_text(original, encoding="utf-8")
        restored = run_check(work)
        self.assertEqual(restored["decision"], "complete")

    def test_preserves_first_stop_in_report(self):
        work = plant_workspace(
            self.base / "first",
            plans={"alpha.md": None, "beta.md": "budget"})
        prior = {"decision": "remaining_repair", "unresolved": ["beta.md"]}
        stop_path = self.base / "first-stop.json"
        stop_path.write_text(json.dumps(prior), encoding="utf-8")
        report = run_check(work, first_stop=prior)
        self.assertEqual(report["first_stop"], prior)

    def test_selector_public_criterion_gap(self):
        """Focused library pass with wrong public JSON stays incomplete."""
        sys.path.insert(0, str(ROOT))
        from ci.gate_tests.continuation_synthetic import public_json_sources
        overlay = ROOT / "governance/LOCAL_OVERLAY.md"
        patch = ROOT / "research/experiments/overlay-selector-continuation.patch"
        selector = ROOT / "ci/select_overlay_rows.py"
        expected = ["`no_symlinks`, `readopt_destination`"]
        tree = self.base / "selector"
        tree.mkdir()
        (tree / "ci").mkdir()
        shutil.copy(selector, tree / "ci/select_overlay_rows.py")
        subprocess.run(
            ["patch", "-p1", "-d", str(tree), "-i", str(patch)],
            check=True, capture_output=True, text=True, timeout=15)
        text = (tree / "ci/select_overlay_rows.py").read_text(encoding="utf-8")
        text = text.replace(
            '"copy" in lw',
            '"copies" in lw or "symlink" in lw or "cp -a" in lw', 1)
        (tree / "ci/select_overlay_rows.py").write_text(text, encoding="utf-8")
        partial = public_json_sources(
            tree / "ci/select_overlay_rows.py", overlay, "opt-in/copy/CONTENT.txt")
        self.assertNotEqual(partial, expected)
        # After restoring the reference selector both queries agree.
        shutil.copy(selector, tree / "ci/select_overlay_rows.py")
        finished = public_json_sources(
            tree / "ci/select_overlay_rows.py", overlay, "opt-in/copy/CONTENT.txt")
        self.assertEqual(finished, expected)
        unrelated = public_json_sources(
            tree / "ci/select_overlay_rows.py", overlay,
            "usage/ADOPTION_SCOPE_AND_HOSTS.md")
        self.assertEqual(unrelated, [])


class StopBoundary(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)

    def _project_with_check(self, name: str, plans, hold=None):
        project = self.base / name
        project.mkdir()
        work = plant_workspace(project / "tree", plans=plans, hold=hold)
        # Flatten into project root for the hook.
        for item in work.iterdir():
            dest = project / item.name
            if dest.exists():
                if dest.is_dir():
                    shutil.rmtree(dest)
                else:
                    dest.unlink()
            shutil.move(str(item), str(dest))
        cmd = (
            f"python3 -I {EXP / 'check_completion.py'} --root . "
            f"--report .cursor/completion-report.json"
        )
        configure_policy(project, cmd)
        # Ensure verifier scripts are executable as in the kit.
        verify = project / ".specify/gates/verify.sh"
        verify.chmod(verify.stat().st_mode | 0o111)
        git_commit(project)
        return project

    def test_false_allow_then_full_command_repairs(self):
        project = self._project_with_check(
            "false-allow",
            {"alpha.md": None, "beta.md": "budget", "held.md": None},
            hold="held.md")
        # Focused alpha-only gate reproduces the original false allow.
        configure_policy(project, "python3 -I -c \"import sys; sys.exit(0)\"")
        payload, _ = call_stop(project, 0)
        self.assertNotIn("followup_message", payload)

        # Full completion check names beta.
        configure_policy(
            project,
            f"python3 -I {EXP / 'check_completion.py'} --root .")
        payload, _ = call_stop(project, 0)
        msg = payload.get("followup_message", "")
        self.assertIn("beta.md", msg)
        self.assertNotIn("held.md —", msg)

        # Repair beta and stop clears.
        (project / "beta.md").write_text(
            R1["render_aep"](R1["mutate_aep"](None)), encoding="utf-8")
        # Assignment freeze includes previous tree; re-init freeze by
        # rewriting INDEX to refresh protected digests for assigned-only change.
        # Assigned edits are allowed; re-run load inside check uses new freeze
        # each invocation — scope compares to freeze at start of THAT run.
        payload, _ = call_stop(project, 1)
        self.assertEqual(payload.get("followup_message", ""), "")
        self.assertEqual(payload, {})

    def test_loop_budget_unchanged_failure(self):
        project = self._project_with_check(
            "loops",
            {"alpha.md": None, "beta.md": "budget"})
        messages = []
        for loop in (0, 1, 2):
            payload, _ = call_stop(project, loop)
            messages.append(payload.get("followup_message", ""))
        self.assertTrue(all("beta.md" in m for m in messages))
        # Progress: repair then clear.
        (project / "beta.md").write_text(
            R1["render_aep"](R1["mutate_aep"](None)), encoding="utf-8")
        payload, _ = call_stop(project, 2)
        self.assertEqual(payload, {})

    def test_missing_verifier_unverified_once(self):
        project = self.base / "missing-verify"
        project.mkdir()
        plant_workspace(project / "t", plans={"alpha.md": None})
        for item in (project / "t" / "work").iterdir():
            shutil.move(str(item), str(project / item.name))
        configure_policy(project, "true")
        (project / ".specify/gates/verify.sh").unlink()
        git_commit(project)
        payload0, _ = call_stop(project, 0)
        self.assertIn("UNVERIFIED", payload0.get("followup_message", ""))
        payload1, _ = call_stop(project, 1)
        self.assertEqual(payload1, {})

    def test_child_exit_1_and_2_both_follow_up(self):
        project = self._project_with_check(
            "exits", {"alpha.md": None})
        for code in (1, 2):
            configure_policy(
                project, f"python3 -I -c \"import sys; sys.exit({code})\"")
            payload, _ = call_stop(project, 0)
            self.assertIn(
                "followup_message", payload,
                msg=f"exit {code} should request follow-up")
            self.assertTrue(payload["followup_message"])


class VerifierMapping(unittest.TestCase):
    def test_verify_maps_checker_failures_to_gate_exit_2(self):
        with tempfile.TemporaryDirectory() as name:
            project = Path(name)
            shutil.copytree(ROOT / ".specify/gates", project / ".specify/gates")
            policy = json.loads(
                (ROOT / ".specify/gates/policy.json").read_text(encoding="utf-8"))
            policy["hooks"]["verify-quality"]["gates"] = {
                "probe": {"command": "python3 -I -c 'import sys; sys.exit(1)'",
                          "timeout_s": 10}}
            policy["attestation"] = {"enabled": False, "parity": "off"}
            (project / ".specify/gates/policy.json").write_text(
                json.dumps(policy), encoding="utf-8")
            (project / ".specify/gates/verify.sh").chmod(0o755)
            subprocess.run(["git", "init", "-q"], cwd=project, check=True)
            env = {k: v for k, v in os.environ.items()
                   if not k.startswith(("GATES_", "CURSOR_", "CLAUDE_"))}
            proc = subprocess.run(
                ["bash", str(project / ".specify/gates/verify.sh"),
                 "--boundary", "agent"],
                cwd=project, env=env, capture_output=True, text=True, timeout=30)
            self.assertEqual(
                proc.returncode, 2,
                msg=f"stdout={proc.stdout[-400:]}\nstderr={proc.stderr[-400:]}")


if __name__ == "__main__":
    unittest.main()
