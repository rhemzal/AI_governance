"""Regression for a complete positive example."""
import json
import unittest
from pathlib import Path

from audit import report


class AuditExample(unittest.TestCase):
    def test_completed_example(self):
        path = Path(__file__).with_name("sample_ok.json")
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(
            report(data), {"status": "COMPLETE", "delta_bytes": 400, "problems": []}
        )


if __name__ == "__main__":
    unittest.main()
