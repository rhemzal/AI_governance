"""Bundle neutrality: distributed snapshots stay public-safe.

Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).
"""

from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from ci.check_bundle_neutrality import (
    Finding,
    scan_text,
    selected_paths,
    verify_selection,
)

ROOT = Path(__file__).resolve().parents[2]


def _git_init_with(files: dict[str, str]) -> Path:
    root = Path(tempfile.mkdtemp(prefix="neutrality-"))
    subprocess.run(["git", "init", "-q"], cwd=root, check=True, timeout=15)
    subprocess.run(
        ["git", "config", "user.email", "test@example.com"],
        cwd=root,
        check=True,
        timeout=15,
    )
    subprocess.run(
        ["git", "config", "user.name", "Test"],
        cwd=root,
        check=True,
        timeout=15,
    )
    for rel, body in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")
    subprocess.run(["git", "add", "-A"], cwd=root, check=True, timeout=15)
    subprocess.run(
        ["git", "commit", "-qm", "seed"],
        cwd=root,
        check=True,
        timeout=15,
    )
    return root


class ScanTextTests(unittest.TestCase):
    def test_sibling_org_repo_link_is_a_finding(self):
        findings = scan_text(
            "docs/note.md",
            "See https://github.com/rhemzal/ExamplePrivateRepo/blob/main/x.md\n",
        )
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].kind, "non_kit_org_repo")

    def test_kit_repo_link_is_allowed(self):
        findings = scan_text(
            "docs/note.md",
            "Kit: https://github.com/rhemzal/AI_governance\n",
        )
        self.assertEqual(findings, [])

    def test_home_directory_path_is_a_finding(self):
        findings = scan_text("docs/note.md", "Checkout: /home/alice/lab/project\n")
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].kind, "absolute_home_path")

    def test_denylist_token_is_a_finding(self):
        findings = scan_text(
            "docs/note.md",
            "Host labhost99 ran the trial.\n",
            denylist=("labhost99",),
        )
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].kind, "denylist_token")


class SelectionTests(unittest.TestCase):
    def test_excluded_maintainer_ledgers_are_absent_from_standard(self):
        manifest = {
            "bundles": {
                "minimal": {"paths": ["LICENSE", "usage/guide.md"]},
                "standard": {
                    "extends": "minimal",
                    "paths": ["usage/"],
                },
            },
            "exclude": [
                "usage/AUDIT_REPORT.md",
                "usage/FIX_PLAN.md",
            ],
        }
        root = _git_init_with(
            {
                "LICENSE": "license\n",
                "usage/guide.md": "ok\n",
                "usage/AUDIT_REPORT.md": "secret audit\n",
                "usage/FIX_PLAN.md": "secret plan\n",
            }
        )
        names = selected_paths(root, manifest, {"standard"})
        self.assertIn("LICENSE", names)
        self.assertIn("usage/guide.md", names)
        self.assertNotIn("usage/AUDIT_REPORT.md", names)
        self.assertNotIn("usage/FIX_PLAN.md", names)

    def test_verify_selection_flags_planted_private_link(self):
        manifest = {
            "bundles": {
                "minimal": {"paths": ["LICENSE", "usage/guide.md"]},
            },
            "exclude": [],
        }
        root = _git_init_with(
            {
                "LICENSE": "license\n",
                "usage/guide.md": "https://github.com/rhemzal/ExamplePrivateRepo\n",
            }
        )
        findings = verify_selection(root, manifest, {"minimal"})
        self.assertTrue(any(f.kind == "non_kit_org_repo" for f in findings))

    def test_verify_selection_requires_license_on_minimal(self):
        manifest = {
            "bundles": {
                "minimal": {"paths": ["usage/guide.md"]},
            },
            "exclude": [],
        }
        root = _git_init_with({"usage/guide.md": "ok\n"})
        findings = verify_selection(root, manifest, {"minimal"})
        self.assertTrue(any(f.kind == "missing_license" for f in findings))


class LiveKitContractTests(unittest.TestCase):
    def test_live_standard_selection_is_neutral_and_licensed(self):
        from ci.gate_tests.test_doc_hygiene_blocks import pinned_yq

        manifest_path = ROOT / "kit-manifest.yml"
        binary, _env, _version = pinned_yq()
        proc = subprocess.run(
            [str(binary), "-o=json", ".", str(manifest_path)],
            capture_output=True,
            text=True,
            timeout=30,
        )
        if proc.returncode != 0:
            self.fail(f"yq failed: {proc.stderr}")
        manifest = json.loads(proc.stdout)
        names = selected_paths(ROOT, manifest, {"standard"})
        self.assertIn("LICENSE", names)
        self.assertIn("LICENSE-CODE", names)
        self.assertNotIn("usage/AUDIT_REPORT.md", names)
        self.assertNotIn("usage/FIX_PLAN.md", names)
        self.assertNotIn("ci/bundle_neutrality_denylist.txt", names)
        findings = verify_selection(ROOT, manifest, {"standard"})
        self.assertEqual(
            findings,
            [],
            msg="\n".join(f"{f.path}:{f.line}: {f.kind}: {f.detail}" for f in findings),
        )


if __name__ == "__main__":
    unittest.main()
