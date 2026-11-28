"""Compare requirement tokens with behavior tokens.

Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).
"""

from __future__ import annotations


def cross_check(spec_ids: list[str], code_tokens: list[str]) -> dict[str, list[str]]:
    """Return tokens that appear on only one of the two lists."""
    spec = set(spec_ids)
    code = set(code_tokens)
    return {
        "missing_from_code": sorted(spec - code),
        "missing_from_spec": sorted(code - spec),
    }
