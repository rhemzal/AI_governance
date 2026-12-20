"""Bundle neutrality: distributed snapshots stay public-safe.

Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).
"""

from __future__ import annotations

import contextlib
import io
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from ci.import_bundle import BundleError
from ci.check_bundle_neutrality import (
    load_denylist,
    main,
    scan_text,
    selected_paths,
    verify_selection,
)

ROOT = Path(__file__).resolve().parents[2]


def _git_init_with(case: unittest.TestCase, files: dict[str, str]) -> Path:
    temp = tempfile.TemporaryDirectory(prefix="neutrality-")
    case.addCleanup(temp.cleanup)
    root = Path(temp.name)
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
            "See https://github.com/" "rhemzal/ExamplePrivateRepo/blob/main/x.md\n",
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
        findings = scan_text("docs/note.md", "Checkout: /" "home/alice/lab/project\n")
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].kind, "absolute_home_path")

    def test_unknown_github_repositories_require_review_for_each_spelling(self):
        target = "example-owner/unreviewed"
        for prefix in ("https://github.com/", "git@github.com:", "ssh://git@github.com/",
                       "https://api.github.com/repos/", "https://raw.githubusercontent.com/"):
            with self.subTest(prefix=prefix):
                self.assertTrue(scan_text("x", prefix + target + ".git"))
                self.assertFalse(scan_text("x", prefix + "GitHub/Spec-Kit.git"))
        self.assertFalse(scan_text("x", "https://docs.github.com/en/actions"))
        self.assertFalse(scan_text("x", "https://github.com/rhemzal/AI_governance.git"))

    def test_windows_and_file_uri_paths_and_portable_examples(self):
        for value in ("C:" + r"\Users\example\repo", "D:/" + "Users/example",
                      "file:///" + "home/example/repo", "file:///" + "Users/example/repo"):
            with self.subTest(value=value):
                self.assertTrue(scan_text("x", value))
        self.assertFalse(scan_text("x", "$HOME/project and ~/project"))

    def test_denylist_token_is_a_finding(self):
        findings = scan_text(
            "docs/note.md",
            "Host labhost99 ran the trial.\n",
            denylist=("labhost99",),
        )
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].kind, "denylist_token")

    def test_local_email_and_gpg_key_id_are_findings(self):
        # Split literals so this test file itself does not trip the live scan.
        email = scan_text(
            "docs/note.md",
            "Contact lab@" "example.local for signing.\n",
        )
        self.assertTrue(any(f.kind == "local_email" for f in email))
        key_id = scan_text(
            "docs/note.md",
            "Use key (`" "ABCDEF" "0123456789" "`) for the annotated tag.\n",
        )
        self.assertTrue(any(f.kind == "gpg_key_id" for f in key_id))
        self.assertFalse(
            scan_text(
                "docs/note.md",
                "Pin commit `ce6abbaca58df9fa5a63291865a2e701acf3e2a7`.\n",
            )
        )

    def test_unquoted_and_prefixed_gpg_key_ids_are_findings(self):
        # Split literals so this test file itself does not trip the live scan.
        key = "ABCDEF" "0123456789"
        for line in (
            f"Use key {key} for the annotated tag.\n",
            f"Use key 0x{key} for the annotated tag.\n",
            f"Use key `0x{key}` for the annotated tag.\n",
        ):
            with self.subTest(form=line.replace(key, "<id>")):
                findings = scan_text("docs/note.md", line)
                self.assertTrue(any(f.kind == "gpg_key_id" for f in findings))
        self.assertFalse(
            scan_text(
                "docs/note.md",
                "Pin commit ce6abbaca58df9fa5a63291865a2e701acf3e2a7 without quotes.\n",
            )
        )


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
            self,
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
            self,
            {
                "LICENSE": "license\n",
                "usage/guide.md": "https://github.com/" "rhemzal/ExamplePrivateRepo\n",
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
        root = _git_init_with(self, {"usage/guide.md": "ok\n"})
        findings = verify_selection(root, manifest, {"minimal"})
        self.assertTrue(any(f.kind == "missing_license" for f in findings))

    def test_unusual_text_files_and_gate_sources_are_scanned_without_echoing_content(self):
        names = ["usage/trace.jsonl", "usage/README", "ci/check_bundle_neutrality.py",
                 "ci/gate_tests/test_bundle_neutrality.py"]
        manifest = {"bundles": {"minimal": {"paths": ["LICENSE", "LICENSE-CODE", *names]}}}
        planted = "synthetic-user"
        root = _git_init_with(self, {"LICENSE": "terms", "LICENSE-CODE": "terms",
                               **{n: "/" + "home/" + planted + "/project" for n in names}})
        config = root / "manifest.json"
        config.write_text(json.dumps(manifest), encoding="utf-8")
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            self.assertEqual(main(["--manifest-json", str(config), "--source", str(root),
                                   "--bundles", "minimal"]), 1)
        self.assertNotIn(planted, out.getvalue())
        for name in names:
            self.assertIn(name + ":1", out.getvalue())

    def test_empty_license_and_unreadable_payload_cannot_pass(self):
        manifest = {"bundles": {"minimal": {"paths": ["LICENSE", "LICENSE-CODE", "usage/"]}}}
        root = _git_init_with(self, {"LICENSE": " ", "LICENSE-CODE": "terms", "usage/data": "ok"})
        with self.assertRaisesRegex(BundleError, "Empty kit license"):
            verify_selection(root, manifest, {"minimal"})
        (root / "LICENSE").write_text("terms")
        (root / "usage/data").write_bytes(b"\xff")
        self.assertTrue(verify_selection(root, manifest, {"minimal"}))

    def test_missing_or_empty_policy_fails_instead_of_skipping_checks(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "policy.txt"
            with self.assertRaises(BundleError):
                load_denylist(path)
            path.write_text("# no entries\n")
            with self.assertRaises(BundleError):
                load_denylist(path)

    def test_manifest_cannot_reintroduce_a_maintainer_record(self):
        manifest = {"bundles": {"minimal": {"paths": ["LICENSE", "LICENSE-CODE", "usage/"]}}}
        root = _git_init_with(self, {"LICENSE": "terms", "LICENSE-CODE": "terms", "usage/AUDIT_REPORT.md": "ok"})
        with self.assertRaisesRegex(BundleError, "Upstream-only"):
            verify_selection(root, manifest, {"minimal"})


class LiveKitContractTests(unittest.TestCase):
    def test_live_standard_and_full_are_neutral_and_licensed(self):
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
        for selection in ("standard", "full"):
            with self.subTest(selection=selection):
                names = selected_paths(ROOT, manifest, {selection})
                self.assertIn("LICENSE", names)
                self.assertIn("LICENSE-CODE", names)
                self.assertNotIn("usage/AUDIT_REPORT.md", names)
                self.assertNotIn("usage/FIX_PLAN.md", names)
                self.assertNotIn("ci/bundle_neutrality_denylist.txt", names)
                self.assertEqual(verify_selection(ROOT, manifest, {selection}), [])


if __name__ == "__main__":
    unittest.main()
