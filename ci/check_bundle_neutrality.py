"""Review the actual files selected by the kit importer, offline.

New GitHub repository targets require review. Check home paths, configured
identifiers and license presence without echoing matched data to CI logs.

Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).
Python standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote

from ci.import_bundle import BundleError, KIT_LICENSES, snapshot

# Reviewed against GitHub's public repository metadata on 2026-12-16.
# Approve specific owner/repository pairs, never an entire owner or domain.
REVIEWED_REPOS = frozenset({
    "bmad-code-org/bmad-method",
    "buildermethods/agent-os",
    "chitti-learns-ai/verif-kit",
    "contains-studio/agents",
    "fission-ai/openspec",
    "github/spec-kit",
    "google/elephant-goldfish-model",
    "google/eng-practices",
    "gsd-build/get-shit-done",
    "harbor-framework/harbor",
    "hindermath/spec-kit-preset-architecture-governance",
    "hindermath/spec-kit-preset-autonomous-run-governance",
    "intellectronica/ruler",
    "lycheeverse/lychee",
    "microsoft/agent-governance-toolkit",
    "mikefarah/yq",
    "obra/superpowers",
    "open-gsd/gsd-core",
    "paladini/specgov",
    "pdewost/coding-constitution",
    "promptfoo/promptfoo",
    "rhemzal/ai_governance",
    "ruvnet/ruflo",
    "schwichtgit/spec-gates",
    "sverweij/dependency-cruiser",
    "ukgovernmentbeis/inspect_ai",
})
GITHUB_RE = re.compile(
    r"(?<![\w.-])(?:(?:www\.)?github\.com[:/]|api\.github\.com/repos/|"
    r"(?:raw\.githubusercontent|codeload\.github)\.com/)"
    r"([a-z0-9_.-]+/[a-z0-9_.-]+)", re.IGNORECASE
)
HOME_PATH_RE = re.compile(
    r"(?<![\w.~$-])(?:/(?:home|Users)/|[a-z]:[\\/]+Users[\\/]+)[^\s/\\]+",
    re.IGNORECASE,
)
# Lab / RFC 6762 .local addresses and 16-hex GPG long key IDs.
# Match quoted, parenthesized, unquoted and 0x-prefixed forms. Hex
# boundaries keep 40-character Git commit SHAs from matching.
LOCAL_EMAIL_RE = re.compile(
    r"(?<![\w.+-])[a-z0-9._%+-]+@[a-z0-9.-]+\.local\b",
    re.IGNORECASE,
)
GPG_KEY_ID_RE = re.compile(
    r"(?<![0-9A-Fa-f])(?:0x)?[0-9A-Fa-f]{16}(?![0-9A-Fa-f])",
)
DENYLIST_PATH = Path(__file__).with_name("bundle_neutrality_denylist.txt")


def load_denylist(path: Path = DENYLIST_PATH) -> tuple[str, ...]:
    if not path.is_file():
        raise BundleError("Run the neutrality gate from the upstream kit with its denylist")
    tokens = tuple(token for raw in path.read_text(encoding="utf-8").splitlines()
                   if (token := raw.split("#", 1)[0].strip()))
    if not tokens:
        raise BundleError("Empty upstream neutrality denylist")
    return tokens


@dataclass(frozen=True)
class Finding:
    path: str
    line: int
    kind: str


def selected_paths(source: Path, manifest: dict, selected: set[str]) -> set[str]:
    files, _ = snapshot(source, manifest, selected)
    return set(files)


def scan_text(
    rel: str, text: str, *, denylist: tuple[str, ...] | None = None,
) -> list[Finding]:
    if denylist is None:
        denylist = load_denylist()
    findings: list[Finding] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        normalized = unquote(line).casefold()
        for match in GITHUB_RE.finditer(normalized):
            repo = match.group(1).rstrip(".").removesuffix(".git")
            if repo not in REVIEWED_REPOS:
                kind = "non_kit_org_repo" if repo.startswith("rhemzal/") else "unreviewed_github_repo"
                findings.append(Finding(rel, lineno, kind))
        if HOME_PATH_RE.search(normalized):
            findings.append(Finding(rel, lineno, "absolute_home_path"))
        if LOCAL_EMAIL_RE.search(normalized):
            findings.append(Finding(rel, lineno, "local_email"))
        if GPG_KEY_ID_RE.search(line):
            findings.append(Finding(rel, lineno, "gpg_key_id"))
        if any(token.casefold() in normalized for token in denylist):
            findings.append(Finding(rel, lineno, "denylist_token"))
    return findings


def verify_files(
    files: dict[str, tuple[bytes, int]], *, denylist: tuple[str, ...] | None = None,
) -> list[Finding]:
    """Inspect the exact bytes the importer will write, regardless of suffix."""
    if denylist is None:
        denylist = load_denylist()
    findings = [Finding(name, 0, "missing_license") for name in KIT_LICENSES if name not in files]
    for rel, (content, _mode) in files.items():
        path_issues = scan_text("<redacted path>", rel, denylist=denylist)
        findings.extend(path_issues)
        label = "<redacted path>" if path_issues else rel
        try:
            text = content.decode("utf-8")
        except UnicodeDecodeError:
            findings.append(Finding(label, 0, "invalid_utf8"))
            continue
        if "\0" in text:
            findings.append(Finding(label, 0, "binary_content"))
        findings.extend(scan_text(label, text, denylist=denylist))
    return findings


def verify_selection(
    source: Path, manifest: dict, selected: set[str], *, denylist: tuple[str, ...] | None = None,
) -> list[Finding]:
    files, _ = snapshot(source, manifest, selected)
    return verify_files(files, denylist=denylist)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--manifest-json",
        required=True,
        help="kit-manifest.yml converted to JSON (yq -o=json)",
    )
    parser.add_argument(
        "--source",
        default=".",
        help="kit checkout root (default: .)",
    )
    parser.add_argument(
        "--bundles",
        default="standard",
        help="comma-separated bundle names (default: standard)",
    )
    args = parser.parse_args(argv)
    manifest = json.loads(Path(args.manifest_json).read_text(encoding="utf-8"))
    selected = {b.strip() for b in args.bundles.split(",") if b.strip()}
    try:
        findings = verify_selection(Path(args.source), manifest, selected)
    except (BundleError, OSError, subprocess.SubprocessError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    if not findings:
        print(f"PASS: bundle neutrality ok for {sorted(selected)}")
        return 0
    for finding in findings:
        where = finding.path if finding.line == 0 else f"{finding.path}:{finding.line}"
        print(f"FAIL: {where}: {finding.kind}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
