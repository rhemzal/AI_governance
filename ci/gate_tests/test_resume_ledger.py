"""Fixture ledger for a stale recorded hash.

Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).
"""

from __future__ import annotations

import hashlib
import unittest

from ci.resume_ledger import stale_paths


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


class ResumeLedger(unittest.TestCase):
    def test_changed_listed_path_is_stale_and_unlisted_path_is_quiet(self):
        original = b"done\n"
        ledger = f"- `a.txt` sha256 `{_sha(original)}`\n"
        files = {"a.txt": original, "b.txt": b"other\n"}

        self.assertEqual(stale_paths(ledger, files.__getitem__), [])

        files["a.txt"] = b"changed\n"
        files["b.txt"] = b"also-changed\n"
        self.assertEqual(stale_paths(ledger, files.__getitem__), ["a.txt"])

    def test_a_matching_listed_path_stays_quiet_beside_a_changed_one(self):
        changed = b"done\n"
        quiet = b"quiet\n"
        ledger = (
            f"- `a.txt` sha256 `{_sha(changed)}`\n"
            f"- `c.txt` sha256 `{_sha(quiet)}`\n"
        )
        files = {"a.txt": b"changed\n", "c.txt": quiet, "b.txt": b"noise\n"}
        self.assertEqual(stale_paths(ledger, files.__getitem__), ["a.txt"])

    def test_the_later_record_for_a_path_wins(self):
        original = b"done\n"
        updated = b"changed\n"
        ledger = (
            f"- `a.txt` sha256 `{_sha(original)}`\n"
            f"- `a.txt` sha256 `{_sha(updated)}`\n"
        )
        files = {"a.txt": updated}
        self.assertEqual(stale_paths(ledger, files.__getitem__), [])
        files["a.txt"] = original
        self.assertEqual(stale_paths(ledger, files.__getitem__), ["a.txt"])

    def test_a_listed_file_that_cannot_be_read_is_stale(self):
        ledger = f"- `gone.txt` sha256 `{_sha(b'done\n')}`\n"

        def read_bytes(path):
            raise FileNotFoundError(path)

        self.assertEqual(stale_paths(ledger, read_bytes), ["gone.txt"])
