#!/usr/bin/env python3
"""Compute a content-aware identity for uncommitted working-tree changes.

Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).

Hashes porcelain status together with blob identities (or absent/link markers),
not status text alone. Two different edits to the same path yield different ids.
Symlinks contribute `link:<target>`; missing paths contribute `absent`. Returns
`clean`, `unknown`, or a 64-character hex digest.
"""

from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
from pathlib import Path, PurePosixPath


def _porcelain_entries(root: Path, data: bytes):
    i = 0
    n = len(data)
    while i < n:
        end = data.index(b"\0", i)
        entry = data[i:end]
        i = end + 1
        if len(entry) < 4:
            continue
        xy = entry[:2].decode("utf-8", errors="replace")
        path = entry[3:].decode("utf-8", errors="replace")
        orig = ""
        if "R" in xy or "C" in xy:
            if i >= n:
                break
            end = data.index(b"\0", i)
            orig = data[i:end].decode("utf-8", errors="replace")
            i = end + 1
        yield xy, path, orig


def _blob_marker(root: Path, rel: str) -> str:
    path = root / rel
    if path.is_symlink():
        target = path.readlink()
        return f"link:{target}"
    if path.is_file():
        proc = subprocess.run(
            ["git", "-C", str(root), "hash-object", "--no-filters", "--stdin-paths"],
            input=f"{rel}\n",
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            return proc.stdout.strip()
        return "hash-failed"
    if path.exists():
        return "other"
    return "absent"


def uncommitted_diff_identity(root: Path | None = None) -> str:
    root = root or Path.cwd()
    proc = subprocess.run(
        [
            "git",
            "-C",
            str(root),
            "status",
            "--porcelain=v1",
            "-z",
            "--untracked-files=all",
        ],
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        return "unknown"
    if not proc.stdout:
        return "clean"

    lines: list[str] = []
    for xy, path, orig in _porcelain_entries(root, proc.stdout):
        blob = _blob_marker(root, path)
        lines.append(f"{xy}\t{blob}\t{orig}\t{path}")

    if not lines:
        return "clean"

    lines.sort()
    payload = "\n".join(lines) + "\n"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def explicit_input_identity(root: Path, inputs: list[str]) -> str:
    root = root.resolve(strict=True)
    entries: list[tuple[str, bytes]] = []
    seen: set[str] = set()

    for raw in inputs:
        rel = PurePosixPath(raw)
        if (
            not raw
            or rel.is_absolute()
            or not rel.parts
            or rel.as_posix() != raw
            or ".." in rel.parts
            or ":" in rel.parts[0]
            or "\\" in raw
            or any(ord(char) < 32 for char in raw)
            or raw in seen
        ):
            raise ValueError("invalid input path")
        seen.add(raw)

        candidate = root
        for part in rel.parts:
            candidate = candidate / part
            if candidate.is_symlink():
                raise ValueError("symlinked input path")
        if not candidate.is_file():
            raise ValueError("missing or non-file input")

        digest = hashlib.sha256()
        with candidate.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        entries.append((raw, digest.digest()))

    if not entries:
        raise ValueError("no input paths")

    identity = hashlib.sha256()
    for path, digest in sorted(entries):
        encoded_path = path.encode("utf-8")
        identity.update(len(encoded_path).to_bytes(8, "big"))
        identity.update(encoded_path)
        identity.update(digest)
    return identity.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--input", action="append", default=[])
    args = parser.parse_args()
    root = Path(args.root).resolve()
    if args.input:
        try:
            print(explicit_input_identity(root, args.input))
        except (OSError, ValueError):
            print(
                "uncommitted_diff_identity: declared inputs must be existing "
                "regular files inside the repository with no symlink components",
                file=sys.stderr,
            )
            return 2
        return 0
    print(uncommitted_diff_identity(root))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
