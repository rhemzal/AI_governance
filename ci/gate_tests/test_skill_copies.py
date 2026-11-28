"""Byte parity for paths shared by the two skill trees.

Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).
"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from ci.skill_copies import differing_shared_paths


ROOT = Path(__file__).resolve().parents[2]


class SkillCopies(unittest.TestCase):
    def test_one_shared_difference_is_reported_and_a_one_sided_file_is_not(self):
        with tempfile.TemporaryDirectory() as tmp:
            left = Path(tmp) / "left"
            right = Path(tmp) / "right"
            (left / "nested").mkdir(parents=True)
            (right / "nested").mkdir(parents=True)
            (left / "nested" / "same.txt").write_bytes(b"same\n")
            (right / "nested" / "same.txt").write_bytes(b"same\n")
            (left / "nested" / "plant.txt").write_bytes(b"left\n")
            (right / "nested" / "plant.txt").write_bytes(b"right\n")
            (left / "only-left.txt").write_bytes(b"left-only\n")
            (right / "only-right.txt").write_bytes(b"right-only\n")
            self.assertEqual(differing_shared_paths(left, right), ["nested/plant.txt"])

    def test_difference_behind_a_symlinked_directory_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            real_left = root / "real-left"
            real_right = root / "real-right"
            real_left.mkdir()
            real_right.mkdir()
            (real_left / "SKILL.md").write_bytes(b"left\n")
            (real_right / "SKILL.md").write_bytes(b"right\n")
            left = root / "left"
            right = root / "right"
            left.mkdir()
            right.mkdir()
            (left / "procedures").symlink_to(real_left, target_is_directory=True)
            (right / "procedures").symlink_to(real_right, target_is_directory=True)
            self.assertEqual(
                differing_shared_paths(left, right),
                ["procedures/SKILL.md"],
            )

    def test_identical_shared_paths_are_quiet(self):
        with tempfile.TemporaryDirectory() as tmp:
            left = Path(tmp) / "left"
            right = Path(tmp) / "right"
            left.mkdir()
            right.mkdir()
            (left / "a.txt").write_bytes(b"same\n")
            (right / "a.txt").write_bytes(b"same\n")
            self.assertEqual(differing_shared_paths(left, right), [])

    def test_real_skill_trees_and_governed_work_pair_match(self):
        self.assertEqual(
            differing_shared_paths(ROOT / ".cursor/skills", ROOT / ".github/skills"),
            [],
        )
        self.assertEqual(
            (ROOT / ".cursor/skills/governed-work/SKILL.md").read_bytes(),
            (ROOT / ".github/skills/governed-work/SKILL.md").read_bytes(),
        )
