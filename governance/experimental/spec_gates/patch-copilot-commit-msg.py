#!/usr/bin/env python3
"""Apply the kit's narrowly scoped commit-msg patch to pinned spec-gates."""

import os
from pathlib import Path
import sys
import tempfile


HOOK_FUNCTION = r'''# AI_GOVERNANCE_COPILOT_TRAILER_FUNCTION_BEGIN
strip_copilot_coauthor_trailer() { # <message-file> <normalized-message>
    local msg_file="$1" message="$2" trailers normalized tmp
    trailers="$(git interpret-trailers --parse --no-divider <<<"$message" 2>/dev/null || true)"
    if ! grep -qiE '^Co-authored-by:[[:space:]]*Copilot[[:space:]]+<223556219[+]Copilot@users[.]noreply[.]github[.]com>[[:space:]]*$' \
        <<<"$trailers"; then
        printf '%s\n' "$message"
        return 0
    fi

    if ! normalized="$(printf '%s\n' "$message" | awk '
        { lines[NR] = $0 }
        END {
            last = NR
            while (last > 0 && lines[last] == "") last--
            start = last
            while (start > 1 && lines[start - 1] != "") start--
            for (i = 1; i < start; i++) print lines[i]
            for (i = start; i <= last; i++) {
                if (tolower(lines[i]) ~ /^co-authored-by:[[:space:]]*copilot[[:space:]]+<223556219[+]copilot@users[.]noreply[.]github[.]com>[[:space:]]*$/) {
                    removed = 1
                } else {
                    print lines[i]
                }
            }
            for (i = last + 1; i <= NR; i++) print lines[i]
            if (!removed) exit 1
        }')"; then
        echo "ERROR: commit-msg could not safely remove the Copilot Co-Authored-By trailer." >&2
        return 1
    fi

    tmp="$(mktemp "${msg_file}.XXXXXX")" || {
        echo "ERROR: commit-msg could not create a temporary message file." >&2
        return 1
    }
    if ! printf '%s\n' "$normalized" >"$tmp" || ! mv "$tmp" "$msg_file"; then
        rm -f "$tmp"
        echo "ERROR: commit-msg could not update the commit message file." >&2
        return 1
    fi
    echo "commit-msg: automatically removed Copilot Co-Authored-By trailer." >&2
    printf '%s\n' "$normalized"
}
# AI_GOVERNANCE_COPILOT_TRAILER_FUNCTION_END
'''

HOOK_CALL = r'''# AI_GOVERNANCE_COPILOT_TRAILER_CALL
if ! MSG="$(strip_copilot_coauthor_trailer "$MSG_FILE" "$MSG")"; then
    exit 1
fi
'''

MSG_FILE_ANCHOR = 'MSG_FILE="$1"\n'
MSG_NORMALIZATION_ANCHOR = '''MSG=$(awk -v c="$COMMENT_CHAR" '$0 == c " ------------------------ >8 ------------------------" { exit } { print }' "$MSG_FILE" \\
    | git -c core.commentChar="$COMMENT_CHAR" stripspace --strip-comments 2>/dev/null) || MSG=$(cat "$MSG_FILE")
'''
MARKERS = (
    "AI_GOVERNANCE_COPILOT_TRAILER_FUNCTION_BEGIN",
    "AI_GOVERNANCE_COPILOT_TRAILER_FUNCTION_END",
    "AI_GOVERNANCE_COPILOT_TRAILER_CALL",
)


def patch_hook(path: Path) -> bool:
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"expected a regular hook file: {path}")
    source = path.read_text(encoding="utf-8")
    marker_counts = tuple(source.count(marker) for marker in MARKERS)
    if any(marker_counts):
        if marker_counts != (1, 1, 1) or "strip_copilot_coauthor_trailer" not in source:
            raise ValueError(f"incomplete or duplicated Copilot trailer patch: {path}")
        return False

    if source.count(MSG_FILE_ANCHOR) != 1:
        raise ValueError(f"expected one MSG_FILE anchor in pinned hook: {path}")
    if source.count(MSG_NORMALIZATION_ANCHOR) != 1:
        raise ValueError(f"expected one message-normalization anchor in pinned hook: {path}")

    patched = source.replace(MSG_FILE_ANCHOR, MSG_FILE_ANCHOR + HOOK_FUNCTION, 1)
    patched = patched.replace(
        MSG_NORMALIZATION_ANCHOR,
        MSG_NORMALIZATION_ANCHOR + HOOK_CALL,
        1,
    )
    mode = path.stat().st_mode & 0o777
    descriptor, temporary = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="") as output:
            output.write(patched)
            output.flush()
            os.fsync(output.fileno())
        os.chmod(temporary, mode)
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
    return True


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(f"usage: {Path(argv[0]).name} <commit-msg-hook>", file=sys.stderr)
        return 2
    try:
        changed = patch_hook(Path(argv[1]))
    except (OSError, UnicodeError, ValueError) as error:
        print(f"hook patch failed: {error}", file=sys.stderr)
        return 1
    print("hook patch: applied" if changed else "hook patch: already applied")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
