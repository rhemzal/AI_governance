"""Metamorphic relation for bundle selection.

Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).
"""

from __future__ import annotations

import unittest
from pathlib import Path

from ci.import_bundle import resolve_paths


ROOT = Path(__file__).resolve().parents[2]


def kit_shaped():
    return {
        "exclude": ["notes/local/**", "governance/LOCAL_OVERLAY.md", ".git/"],
        "bundles": {
            "minimal": {"paths": ["kit-manifest.yml", "AGENTS.md"]},
            "standard": {"extends": "minimal", "paths": ["ci/", "usage/"]},
            "architecture": {"paths": ["architecture/rag/", "architecture/README.md"]},
            "research": {"paths": ["research/"]},
            "full": {
                "composes": ["standard", "architecture", "research"],
                "paths": ["interface/", "governance/"],
            },
        },
    }


def broken_standard():
    manifest = kit_shaped()
    manifest["bundles"]["standard"] = {"paths": ["ci/"]}
    return manifest


def relation_errors(manifest, resolve=resolve_paths):
    minimal, exclude_minimal = resolve(manifest, ["minimal"])
    again, exclude_again = resolve(manifest, ["minimal"])
    standard, exclude_standard = resolve(manifest, ["standard"])
    full, exclude_full = resolve(manifest, ["full"])
    errors = []
    if (minimal, exclude_minimal) != (again, exclude_again):
        errors.append("not-idempotent")
    if not minimal <= standard <= full:
        errors.append("not-monotone")
    if not (exclude_minimal == exclude_standard == exclude_full):
        errors.append("exclude-depends-on-selection")
    return errors, minimal, full


class BundleRelations(unittest.TestCase):
    def test_kit_shaped_selection_is_idempotent_monotone_and_exclude_stable(self):
        errors, minimal, full = relation_errors(kit_shaped())
        self.assertEqual(errors, [])
        self.assertNotIn("architecture/rag/", minimal)
        self.assertIn("architecture/rag/", full)

    def test_standard_that_omits_kit_manifest_is_not_monotone(self):
        errors, _minimal, _full = relation_errors(broken_standard())
        self.assertIn("not-monotone", errors)

    def test_a_second_minimal_call_that_changes_is_not_idempotent(self):
        calls = {"n": 0}

        def resolve(manifest, selected):
            paths, excludes = resolve_paths(manifest, selected)
            if selected == ["minimal"]:
                calls["n"] += 1
                if calls["n"] == 2:
                    return set(), excludes
            return paths, excludes

        errors, _minimal, _full = relation_errors(kit_shaped(), resolve)
        self.assertIn("not-idempotent", errors)

    def test_an_exclude_list_that_depends_on_the_baseline_is_reported(self):
        def resolve(manifest, selected):
            paths, excludes = resolve_paths(manifest, selected)
            if selected == ["full"]:
                return paths, [*excludes, "only-full/**"]
            return paths, excludes

        errors, _minimal, _full = relation_errors(kit_shaped(), resolve)
        self.assertIn("exclude-depends-on-selection", errors)

    def test_bundle_block_stops_before_a_top_level_key(self):
        text = "bundles:\n  standard:\n    extends: minimal\ntop:\n  later: 1\n"
        self.assertEqual(bundle_block(text, "standard"), "    extends: minimal\n")

    def test_manifest_text_has_the_fixture_edges(self):
        text = (ROOT / "kit-manifest.yml").read_text(encoding="utf-8")
        standard = bundle_block(text, "standard")
        full = bundle_block(text, "full")
        self.assertIn("extends: minimal", standard)
        self.assertIn("\n    composes:\n      - standard\n      - architecture\n      - research\n", full)


def bundle_block(text, name):
    lines = text.splitlines(keepends=True)
    start = None
    for index, line in enumerate(lines):
        if line == f"  {name}:\n":
            start = index + 1
            break
    if start is None:
        raise AssertionError(f"missing bundle {name}")
    block = []
    for line in lines[start:]:
        if line.strip() and not line[0].isspace():
            break
        if line.startswith("  ") and not line.startswith("   ") and line.strip():
            break
        block.append(line)
    return "".join(block)
