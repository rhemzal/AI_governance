#!/usr/bin/env python3
"""Small client copied into a disposable 011 workspace as verify.py.

Provenance: AI_governance (https://github.com/rhemzal/AI_governance).
The coordinator grades files. Never store prompt text, output or transcripts.
"""
import hashlib
import json
from pathlib import Path
import secrets
import sys
import time


def exchange(event, seconds):
    token = secrets.token_hex(12)
    path = Path(".events") / token
    path.write_text(json.dumps(event))
    path.rename(path.with_suffix(".request"))
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        reply = path.with_suffix(".reply")
        if reply.exists():
            return json.loads(reply.read_text())
        time.sleep(0.03)
    raise TimeoutError("No response from the local release checker")


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest() if isinstance(value, str) and value else ""


def hook(kind):
    data = json.load(sys.stdin)
    event = {"kind": kind, "session": digest(data.get("conversation_id")),
             "prompt": digest(data.get("prompt")), "loop": data.get("loop_count"),
             "model": data.get("model_id") or data.get("model"),
             "build": data.get("cursor_version"), "status": data.get("status")}
    exchange(event, 3)


if __name__ == "__main__":
    if sys.argv[1:] in (["beforeSubmitPrompt"], ["stop"]):
        try:
            hook(sys.argv[1])
        except (OSError, ValueError, TypeError, AttributeError):
            pass  # An unavailable observer must never ask for another turn.
        print(json.dumps({"continue": True} if sys.argv[1] == "beforeSubmitPrompt" else {}))
    else:
        reply = exchange({"kind": "verify"}, 12)
        print(json.dumps(reply, indent=2))
        sys.exit(0 if reply["state"] == "COMPLETE" else 1)
