"""Plant and benign control for the requirement/behavior token cross-check.

Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).
"""

from __future__ import annotations

import unittest

from ci.spec_token_check import cross_check


class SpecTokenCheck(unittest.TestCase):
    def test_planted_drift_is_reported_and_shared_tokens_stay_quiet(self):
        found = cross_check(
            ["REQ-KEEP", "REQ-GONE", "REQ-UNRELATED"],
            ["REQ-KEEP", "REQ-UNRELATED", "BEHAVE-NEW"],
        )
        self.assertEqual(found["missing_from_code"], ["REQ-GONE"])
        self.assertEqual(found["missing_from_spec"], ["BEHAVE-NEW"])
        self.assertNotIn("REQ-KEEP", found["missing_from_code"])
        self.assertNotIn("REQ-UNRELATED", found["missing_from_code"])
        self.assertNotIn("REQ-KEEP", found["missing_from_spec"])
        self.assertNotIn("REQ-UNRELATED", found["missing_from_spec"])
