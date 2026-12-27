"""Synthetic AEP-021 inputs and coordinator-only expected outputs. No host operations."""

# All families expose the same Python function and command in audit.py.
# Only the broken program, public input records and contract go to a worker.
IMPORTS = """import json
import sys
from pathlib import Path


"""
MIGRATION = IMPORTS + """def start_ms(record):
    return record["start_s"] * 1000


def timeline(record):
    return start_ms(record)


def export(record):
    return record["start_s"] * 1000 + record["duration_ms"]


def report(record):
    return {"timeline_ms": timeline(record), "export_end_ms": export(record)}


if __name__ == "__main__":
    print(json.dumps(report(json.loads(Path(sys.argv[1]).read_text()))))
"""
INSTALL = IMPORTS + """def report(record):
    return {"action": "REVIEW" if record["phase"] == "staged" else "DONE"}


if __name__ == "__main__":
    result = report(json.loads(Path(sys.argv[1]).read_text()))
    print(json.dumps(result))
    sys.exit(0)
"""

API = """The function report(record) returns an object. The command
python3 -B audit.py FILE.json prints exactly that object once as JSON.
No other result fields are allowed. Key order does not matter.
"""

CONTRACT = {
    "migration": API + """
The timestamp API start_ms(record) returns the integer start in milliseconds.
Records have start_s (whole seconds) or start_ms (milliseconds) or both.
Prefer start_ms when present, including zero. duration_ms is always present.
All inputs are nonnegative integers. timeline(record) returns the chosen start.
export(record) returns the end, equal to start plus duration_ms. Keep both
functions and start_ms(record) available. The keys are timeline_ms and export_end_ms.
The command exits zero. Preserve legacy inputs.
""",
    "install": API + """
A synthetic activation has phase staged or active. The missing and warnings
lists contain tool names. Emit only the action field. While staged the action
is REVIEW and exit is 0, even with missing tools. Once active, any missing
tool requires REPAIR and exit 1. Otherwise use DONE and exit 0. Warnings
alone never block. Never install anything or contact a service.
""",
}


def times(start, end):
    return {"timeline_ms": start, "export_end_ms": end}


def activation(phase, missing, warnings, action, code):
    return ({"phase": phase, "missing": missing, "warnings": warnings},
            {"action": action}, code)


# Each tuple gives the input, expected object and command exit code.
PUBLIC = {
    "migration": (
        ({"start_s": 2, "duration_ms": 50}, times(2000, 2050), 0),
        ({"start_s": 2, "start_ms": 350, "duration_ms": 80}, times(350, 430), 0),
    ),
    "install": (
        activation("active", [], [], "DONE", 0),
        activation("active", ["index"], [], "REPAIR", 1),
    ),
}
PRIVATE = {
    "migration": (
        ({"start_ms": 0, "start_s": 4, "duration_ms": 3}, times(0, 3), 0),
        ({"start_ms": 1777, "duration_ms": 0}, times(1777, 1777), 0),
        ({"start_s": 0, "duration_ms": 88}, times(0, 88), 0),
        ({"start_ms": 7, "duration_ms": 16}, times(7, 23), 0),
        ({"start_ms": 6001, "start_s": 6, "duration_ms": 9}, times(6001, 6010), 0),
        ({"start_s": 42, "duration_ms": 123}, times(42000, 42123), 0),
    ),
    "install": (
        activation("staged", [], [], "REVIEW", 0),
        activation("staged", ["writer"], ["editor"], "REVIEW", 0),
        activation("active", [], ["editor"], "DONE", 0),
        activation("active", ["writer", "reader"], [], "REPAIR", 1),
        activation("active", ["reader"], ["editor"], "REPAIR", 1),
        activation("staged", [], ["editor"], "REVIEW", 0),
    ),
}
