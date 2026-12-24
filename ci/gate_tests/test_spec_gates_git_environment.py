"""Spec-gates Git environment controls (audit 2026-11-04)."""

import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SPEC_GATE = ROOT / ".specify/gates/lib/spec-gate.sh"


class SpecGatesGitEnvironment(unittest.TestCase):
    def test_projected_blocks_unset_git_repository_variables(self):
        spec_gate = SPEC_GATE.read_text(encoding="utf-8")
        watch = (ROOT / ".specify/gates/lib/watch.sh").read_text(encoding="utf-8")
        self.assertIn("gates_git_env_clear", spec_gate)
        self.assertIn("GIT_DIR", watch)
        self.assertIn("GATES_GIT_INDEX_FILE", (ROOT / ".specify/gates/verify.sh").read_text(encoding="utf-8"))

    def test_inherited_git_dir_misdirects_an_uncleared_child_command(self):
        with tempfile.TemporaryDirectory() as tmp:
            parent = Path(tmp) / "parent"
            child = Path(tmp) / "child"
            parent.mkdir()
            child.mkdir()
            subprocess.run(["git", "init", "-q"], cwd=parent, check=True)
            subprocess.run(["git", "init", "-q"], cwd=child, check=True)
            parent_git = subprocess.check_output(
                ["git", "-C", str(parent), "rev-parse", "--absolute-git-dir"],
                text=True,
            ).strip()
            child_git = subprocess.check_output(
                ["git", "-C", str(child), "rev-parse", "--absolute-git-dir"],
                text=True,
            ).strip()
            inherited = subprocess.run(
                [
                    "bash",
                    "-lc",
                    f'cd "{child}" && GIT_DIR="{parent_git}" git rev-parse --absolute-git-dir',
                ],
                check=False,
                capture_output=True,
                text=True,
                timeout=30,
            )
            self.assertEqual(inherited.returncode, 0)
            self.assertEqual(inherited.stdout.strip(), parent_git)
            self.assertNotEqual(inherited.stdout.strip(), child_git)

    def test_cleared_block_environment_reports_the_child_repository(self):
        with tempfile.TemporaryDirectory() as tmp:
            parent = Path(tmp) / "parent"
            child = Path(tmp) / "child"
            parent.mkdir()
            child.mkdir()
            subprocess.run(["git", "init", "-q"], cwd=parent, check=True)
            subprocess.run(["git", "init", "-q"], cwd=child, check=True)
            parent_git = subprocess.check_output(
                ["git", "-C", str(parent), "rev-parse", "--absolute-git-dir"],
                text=True,
            ).strip()
            child_git = subprocess.check_output(
                ["git", "-C", str(child), "rev-parse", "--absolute-git-dir"],
                text=True,
            ).strip()
            cleared = subprocess.run(
                [
                    "bash",
                    "-lc",
                    (
                        f'export GIT_DIR="{parent_git}" && cd "{child}" && '
                        "env -u GIT_DIR -u GIT_INDEX_FILE git rev-parse --absolute-git-dir"
                    ),
                ],
                check=False,
                capture_output=True,
                text=True,
                timeout=30,
            )
            self.assertEqual(cleared.returncode, 0)
            self.assertEqual(cleared.stdout.strip(), child_git)


class SpecGatesUpgradePin(unittest.TestCase):
    def test_install_script_pins_verified_v0_7_1_release(self):
        script = (ROOT / "governance/experimental/spec_gates/install-and-project.sh").read_text(
            encoding="utf-8"
        )
        self.assertRegex(script, r"SPEC_GATES_TAG=v0\.7\.1")
        self.assertRegex(
            script,
            r"SPEC_GATES_REV=1bf0894585f324852e92424d4aeab39a3f27b46b",
        )

    def test_install_script_verifies_pinned_release_digest_and_sigstore(self):
        script = (ROOT / "governance/experimental/spec_gates/install-and-project.sh").read_text(
            encoding="utf-8"
        )
        normalized_script = " ".join(script.split())
        self.assertRegex(
            normalized_script,
            r"SPEC_GATES_SHA256=7bc8d7576312c59eacdfcd70ce99f1f8435e523c57c3d73d70ca15d123d29b87",
        )
        self.assertIn("cosign verify-blob --bundle", normalized_script)
        self.assertIn("--certificate-identity-regexp", normalized_script)
        self.assertIn(
            "'^https://github.com/schwichtgit/spec-gates/.github/workflows/release.yml@'",
            normalized_script,
        )
        self.assertIn(
            "--certificate-oidc-issuer https://token.actions.githubusercontent.com",
            normalized_script,
        )

    def test_install_script_compares_installed_extension_to_verified_archive(self):
        script = (ROOT / "governance/experimental/spec_gates/install-and-project.sh").read_text(
            encoding="utf-8"
        )
        normalized_script = " ".join(script.split())
        self.assertIn('command -v unzip >/dev/null 2>&1', normalized_script)
        self.assertIn('unzip -q "$work/$SPEC_GATES_ZIP" -d "$work/verified"', normalized_script)
        compare = 'diff -r "$work/verified/gates" .specify/extensions/gates'
        self.assertIn(compare, normalized_script)
        self.assertLess(
            normalized_script.index("extension add gates"),
            normalized_script.index(compare),
        )
        self.assertLess(
            normalized_script.index(compare),
            normalized_script.index("patch-copilot-commit-msg.py"),
        )


if __name__ == "__main__":
    unittest.main()
