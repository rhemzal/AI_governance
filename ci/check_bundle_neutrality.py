"""Scan selected import-bundle files for public-neutrality hazards.

Checks resolved bundle trees (not the whole maintainer checkout) for:
- sibling GitHub repos under the kit org other than AI_governance
- absolute home-directory paths
- configured denylist tokens (lab hosts / internal project names)
- missing LICENSE / LICENSE-CODE on minimal and standard baselines

Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).
Python standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from ci.import_bundle import BundleError, excluded, resolve_paths

KIT_ORG = "rhemzal"
KIT_REPO = "AI_governance"

ORG_REPO_RE = re.compile(
    rf"(?i)(?:https?://)?(?:www\.)?github\.com/{KIT_ORG}/([A-Za-z0-9_.-]+)"
)
HOME_PATH_RE = re.compile(r"(?i)(?:^|[\s`\"'(=])(/(?:home|Users)/[^\s`\"')]+)")

TEXT_SUFFIXES = {
    ".md",
    ".txt",
    ".yml",
    ".yaml",
    ".json",
    ".py",
    ".sh",
    ".toml",
    ".cfg",
    ".ini",
    ".template",
    ".mdc",
}
TEXT_NAMES = {"LICENSE", "LICENSE-CODE", "AGENTS.md", "Makefile"}

# Meta paths define the gate; their fixtures and token lists must not fail it.
SKIP_CONTENT_SCAN = frozenset(
    {
        "ci/check_bundle_neutrality.py",
        "ci/bundle_neutrality_denylist.txt",
        "ci/gate_tests/test_bundle_neutrality.py",
    }
)

DENYLIST_PATH = Path(__file__).with_name("bundle_neutrality_denylist.txt")


def load_denylist(path: Path = DENYLIST_PATH) -> tuple[str, ...]:
    if not path.is_file():
        return ()
    tokens: list[str] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip()
        if line:
            tokens.append(line)
    return tuple(tokens)


DEFAULT_DENYLIST = load_denylist()


@dataclass(frozen=True)
class Finding:
    path: str
    line: int
    kind: str
    detail: str


def selected_paths(source: Path, manifest: dict, selected: set[str]) -> set[str]:
    """Return tracked relative paths that an import of ``selected`` would copy."""
    import subprocess

    source = Path(source)
    paths, excludes = resolve_paths(manifest, selected)
    raw = subprocess.run(
        ["git", "-C", str(source), "ls-files", "-z"],
        check=True,
        capture_output=True,
        timeout=15,
    ).stdout
    inventory = {name for name in raw.decode("utf-8").split("\0") if name}
    names: set[str] = set()
    for entry in sorted(paths):
        if entry.endswith("/"):
            candidates = {p for p in inventory if p.startswith(entry)}
        else:
            candidates = {entry} & inventory
        if not candidates:
            raise BundleError(f"Selected path has no tracked source content: {entry}")
        names.update(p for p in candidates if not excluded(p, excludes))
    return names


def scan_text(
    rel: str,
    text: str,
    *,
    denylist: tuple[str, ...] = DEFAULT_DENYLIST,
) -> list[Finding]:
    findings: list[Finding] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        for match in ORG_REPO_RE.finditer(line):
            repo = match.group(1)
            if repo.casefold() != KIT_REPO.casefold():
                findings.append(
                    Finding(
                        rel,
                        lineno,
                        "non_kit_org_repo",
                        f"{KIT_ORG}/{repo}",
                    )
                )
        for match in HOME_PATH_RE.finditer(line):
            findings.append(
                Finding(rel, lineno, "absolute_home_path", match.group(1))
            )
        lower = line.casefold()
        for token in denylist:
            if token.casefold() in lower:
                findings.append(
                    Finding(rel, lineno, "denylist_token", token)
                )
    return findings


def _is_text(path: str) -> bool:
    name = Path(path).name
    if name in TEXT_NAMES or name.startswith("LICENSE"):
        return True
    return Path(path).suffix.casefold() in TEXT_SUFFIXES


def verify_selection(
    source: Path,
    manifest: dict,
    selected: set[str],
    *,
    denylist: tuple[str, ...] = DEFAULT_DENYLIST,
) -> list[Finding]:
    source = Path(source)
    names = selected_paths(source, manifest, selected)
    findings: list[Finding] = []
    baselines = selected & {"minimal", "standard", "full"}
    if baselines:
        for required in ("LICENSE", "LICENSE-CODE"):
            if required not in names:
                findings.append(
                    Finding(
                        required,
                        0,
                        "missing_license",
                        f"{required} missing from {sorted(selected)} selection",
                    )
                )
    for rel in sorted(names):
        if rel in SKIP_CONTENT_SCAN or not _is_text(rel):
            continue
        text = (source / rel).read_text(encoding="utf-8", errors="replace")
        findings.extend(scan_text(rel, text, denylist=denylist))
    return findings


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
    except BundleError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    if not findings:
        print(f"PASS: bundle neutrality ok for {sorted(selected)}")
        return 0
    for finding in findings:
        where = finding.path if finding.line == 0 else f"{finding.path}:{finding.line}"
        print(f"FAIL: {where}: {finding.kind}: {finding.detail}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
