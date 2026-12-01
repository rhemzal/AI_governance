"""Commit-message hook behavior for Copilot attribution trailers."""

import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PROJECTED_GATES = ROOT / ".specify/gates"
COPILOT_TRAILER = (
    "Co-authored-by: Copilot "
    "<223556219+Copilot@users.noreply.github.com>"
)
GIT_CONTEXT_KEYS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_PREFIX",
    "GIT_COMMON_DIR",
    "GIT_OBJECT_DIRECTORY",
    "GIT_ALTERNATE_OBJECT_DIRECTORIES",
    "GIT_QUARANTINE_PATH",
    "GIT_CONFIG",
    "GIT_CONFIG_PARAMETERS",
)


class CommitMessageHookCopilotTrailer(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.env = os.environ.copy()
        for key in GIT_CONTEXT_KEYS:
            self.env.pop(key, None)

        self._git("init", "-q")
        self._git("config", "user.email", "probe@example.com")
        self._git("config", "user.name", "probe")
        (self.root / "README.md").write_text("probe\n", encoding="utf-8")
        self._git("add", "README.md")
        self._git("commit", "-qm", "init")
        self.initial_head = self._head()

        gates = self.root / ".specify/gates"
        (gates / "hooks").mkdir(parents=True)
        shutil.copytree(PROJECTED_GATES / "lib", gates / "lib")
        shutil.copy2(
            PROJECTED_GATES / "hooks/commit-msg",
            gates / "hooks/commit-msg",
        )
        shutil.copy2(
            PROJECTED_GATES / ".runtime-version",
            gates / ".runtime-version",
        )
        shutil.copy2(PROJECTED_GATES / "policy.json", gates / "policy.json")
        shutil.copy2(
            PROJECTED_GATES / "hooks/commit-msg",
            self.root / ".git/hooks/commit-msg",
        )
        self.message_file = self.root / "COMMIT_EDITMSG"

    def _git(self, *args):
        subprocess.run(
            ["git", *args],
            cwd=self.root,
            env=self.env,
            check=True,
            timeout=30,
            capture_output=True,
            text=True,
        )

    def _run_hook(self, message):
        self.message_file.write_text(message, encoding="utf-8")
        (self.root / "change.txt").write_text("change\n", encoding="utf-8")
        self._git("add", "change.txt")
        return subprocess.run(
            [
                "git",
                "commit",
                "-F",
                str(self.message_file),
            ],
            cwd=self.root,
            env=self.env,
            check=False,
            timeout=30,
            capture_output=True,
            text=True,
        )

    def _head(self):
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            cwd=self.root,
            env=self.env,
            text=True,
            timeout=30,
        ).strip()

    def test_strips_only_copilot_trailer_and_preserves_message(self):
        body = (
            "fix: normalize Copilot commit attribution\n\n"
            "This body describes the Copilot attribution as prose.\n"
            "That sentence must remain.\n\n"
            "Reviewed-by: Maintainer <maintainer@example.com>\n"
            f"{COPILOT_TRAILER}\n"
        )

        result = self._run_hook(body)

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        rewritten = subprocess.check_output(
            ["git", "show", "-s", "--format=%B", "HEAD"],
            cwd=self.root,
            env=self.env,
            text=True,
            timeout=30,
        )
        self.assertNotIn(COPILOT_TRAILER, rewritten)
        self.assertIn("That sentence must remain.", rewritten)
        self.assertIn(
            "Reviewed-by: Maintainer <maintainer@example.com>", rewritten
        )

    def test_does_not_strip_copilot_like_text_from_body(self):
        message = (
            "fix: preserve attribution prose\n\n"
            "This example contains the literal line below:\n"
            f"{COPILOT_TRAILER}\n"
            "It is prose, not a footer trailer.\n"
        )

        result = self._run_hook(message)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Co-Authored-By trailer detected", result.stderr)
        self.assertEqual(self._head(), self.initial_head)

    def test_keeps_rejecting_other_coauthor_trailers(self):
        message = (
            "fix: preserve other coauthor policy\n\n"
            "Co-authored-by: Alice <alice@example.com>\n"
        )

        result = self._run_hook(message)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Co-Authored-By trailer detected", result.stderr)
        self.assertEqual(self._head(), self.initial_head)


if __name__ == "__main__":
    unittest.main()
