"""Compare a ledger hash with the bytes it names.

A file named in progress.md with a different hash than the recorded sha256 is
stale. A listed path that cannot be read is stale. A path the ledger does not
name is quiet.

Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).
"""

from __future__ import annotations

import hashlib
import re


_LINE = re.compile(r"(?m)^\s*- `([^`]+)` sha256 `([0-9a-fA-F]{64})`")


def stale_paths(ledger_text: str, read_bytes) -> list[str]:
    """Return sorted paths whose current sha256 differs from the last ledger line."""
    latest: dict[str, str] = {}
    for path, recorded in _LINE.findall(ledger_text):
        latest[path] = recorded
    stale: list[str] = []
    for path, recorded in latest.items():
        try:
            data = read_bytes(path)
        except (OSError, KeyError):
            stale.append(path)
            continue
        current = hashlib.sha256(data).hexdigest()
        if current != recorded.lower():
            stale.append(path)
    return sorted(stale)
