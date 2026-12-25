#!/usr/bin/env python3
"""Adapt Cursor/Grok Agents Window preToolUse events to the Claude gate hooks."""

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys


DECISION_PRIORITY = {"allow": 1, "ask": 2, "deny": 3}
KIND_HOOKS = {
    "files": ("protect-files.sh",),
    "shell": ("validate-bash.sh", "validate-pr.sh"),
}
CHILD_TIMEOUT_S = 50


class AdapterError(Exception):
    pass


def _deny(reason: str) -> dict:
    message = reason.strip() or "The PreToolUse adapter could not verify this action."
    return {
        "continue": True,
        "permission": "deny",
        "user_message": message,
        "agent_message": message,
    }


def _context(payload: dict) -> tuple[Path, Path]:
    cwd_value = payload.get("cwd") or os.getcwd()
    cwd = Path(cwd_value).resolve(strict=True)
    if not cwd.is_dir():
        raise AdapterError("The hook working directory is not a directory.")

    root_value = (
        payload.get("workspaceRoot")
        or os.environ.get("GROK_WORKSPACE_ROOT")
        or cwd_value
    )
    root = Path(root_value).resolve(strict=True)
    hooks_dir = root / ".claude" / "hooks" / "gates"
    if not root.is_dir() or not hooks_dir.is_dir():
        raise AdapterError("Claude gate hooks are unavailable in the workspace.")
    return root, cwd


def _claude_input(payload: dict, kind: str) -> tuple[dict, Path, Path]:
    root, cwd = _context(payload)
    tool_name = payload.get("toolName") or payload.get("tool_name")
    tool_input = payload.get("toolInput") or payload.get("tool_input")
    if not isinstance(tool_name, str) or not isinstance(tool_input, dict):
        raise AdapterError("The PreToolUse event has no valid tool name or input.")

    if kind == "files":
        if tool_name not in {"Write", "Edit"}:
            raise AdapterError(f"Unsupported file tool: {tool_name}")
        claude_tool = tool_name
    elif kind == "shell":
        if tool_name not in {"Shell", "Bash"}:
            raise AdapterError(f"Unsupported shell tool: {tool_name}")
        claude_tool = "Bash"
    else:
        raise AdapterError(f"Unsupported PreToolUse adapter kind: {kind}")

    claude_payload = {
        "hook_event_name": "PreToolUse",
        "tool_name": claude_tool,
        "tool_input": tool_input,
        "cwd": str(cwd),
    }
    if isinstance(payload.get("sessionId"), str):
        claude_payload["session_id"] = payload["sessionId"]
    return claude_payload, root, cwd


def _parse_decision(stdout: str) -> tuple[str | None, str]:
    if not stdout.strip():
        return None, ""
    try:
        response = json.loads(stdout)
    except json.JSONDecodeError as error:
        raise AdapterError(f"Claude hook returned invalid JSON: {error}") from error
    if not isinstance(response, dict):
        raise AdapterError("Claude hook returned a non-object response.")

    nested = response.get("hookSpecificOutput")
    if nested is not None:
        if not isinstance(nested, dict):
            raise AdapterError("Claude hook returned invalid hookSpecificOutput.")
        event_name = nested.get("hookEventName")
        if event_name not in (None, "PreToolUse"):
            raise AdapterError(f"Claude hook returned an unexpected event: {event_name}")
        decision = nested.get("permissionDecision")
        reason = nested.get("permissionDecisionReason", "")
    else:
        decision = response.get("permission")
        reason = response.get("user_message", "")

    if decision is None:
        return None, ""
    if decision not in DECISION_PRIORITY:
        raise AdapterError(f"Claude hook returned an unsupported decision: {decision}")
    if not isinstance(reason, str):
        raise AdapterError("Claude hook returned a non-text decision reason.")
    return decision, reason


def _run_hook(root: Path, cwd: Path, name: str, payload: dict) -> tuple[str | None, str]:
    hook = root / ".claude" / "hooks" / "gates" / name
    if hook.is_symlink() or not hook.is_file():
        raise AdapterError(f"Required Claude hook is missing or unsafe: {name}")

    environment = os.environ.copy()
    environment["CLAUDE_PROJECT_DIR"] = str(root)
    try:
        result = subprocess.run(
            ["bash", str(hook)],
            cwd=cwd,
            env=environment,
            input=json.dumps(payload),
            capture_output=True,
            text=True,
            timeout=CHILD_TIMEOUT_S,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        raise AdapterError(f"Could not complete Claude hook {name}: {error}") from error

    if result.returncode == 2:
        return "deny", result.stderr.strip() or f"Claude hook {name} denied the action."
    if result.returncode != 0:
        raise AdapterError(
            f"Claude hook {name} failed with exit {result.returncode}: "
            f"{result.stderr.strip()}"
        )
    return _parse_decision(result.stdout)


def evaluate(kind: str, payload: dict) -> dict:
    claude_payload, root, cwd = _claude_input(payload, kind)
    decisions = []
    for name in KIND_HOOKS[kind]:
        decisions.append(_run_hook(root, cwd, name, claude_payload))

    decision, reason = max(
        decisions,
        key=lambda item: DECISION_PRIORITY.get(item[0], 0),
        default=(None, ""),
    )
    if decision is None:
        return {"continue": True}

    response = {"continue": True, "permission": decision}
    if reason:
        response["user_message"] = reason
        response["agent_message"] = reason
    return response


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--kind", required=True)
    args = parser.parse_args(argv)

    try:
        payload = json.load(sys.stdin)
        if not isinstance(payload, dict):
            raise AdapterError("The PreToolUse event must be a JSON object.")
        response = evaluate(args.kind, payload)
    except (AdapterError, OSError, json.JSONDecodeError, TypeError, ValueError) as error:
        response = _deny(str(error))

    print(json.dumps(response, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
