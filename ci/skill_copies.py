"""Compare bytes of paths that exist in two trees.

Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).
"""

from __future__ import annotations

import os
from pathlib import Path


def _files(root: Path) -> set[str]:
    """Relative file paths, following directory symlinks. A repeated real directory is skipped."""
    names: set[str] = set()
    seen: set[str] = set()
    for dirpath, dirnames, filenames in os.walk(root, followlinks=True):
        real = os.path.realpath(dirpath)
        if real in seen:
            dirnames[:] = []
            continue
        seen.add(real)
        base = Path(dirpath)
        for filename in filenames:
            path = base / filename
            if path.is_file():
                names.add(path.relative_to(root).as_posix())
    return names


def differing_shared_paths(left: Path, right: Path) -> list[str]:
    """Return shared relative paths whose bytes differ. One-sided paths are quiet."""
    shared = _files(left) & _files(right)
    return sorted(
        name
        for name in shared
        if (left / name).read_bytes() != (right / name).read_bytes()
    )
