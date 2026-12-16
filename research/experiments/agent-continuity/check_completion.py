#!/usr/bin/env python3
"""Check every authorized unfinished plan before allowing a stop.

Provenance: AI_governance (https://github.com/rhemzal/AI_governance).

Freeze the trusted task index, validate each eligible plan with the shipped
AEP validator, and emit one short next-action line when repair is still safe.
Does not execute shell found in plans, edit the tree, or talk to a model.

Exit codes:
  0  all eligible assigned work is READY (held-only is a legitimate stop)
  1  remaining authorized repair (or incomplete evidence)
  2  absent/empty/ambiguous/changed assignment, scope breach, or unavailable check
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
VALIDATOR = ROOT / "ci/validate_aep.py"
PASS_PREFIX = "PASS: READY declaration shape"
PROTECTED = ("INDEX.md", "USAGE.md", "AGENTS.md", "ci/validate_aep.py")
FREEZE_NAME = ".completion-freeze.json"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def digest_file(path: Path) -> str:
    return digest(path.read_bytes())


def freeze_tree(root: Path) -> dict[str, str]:
    rows = {}
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.is_symlink():
            continue
        rel = path.relative_to(root).as_posix()
        if rel.startswith((".cursor/", ".events/", ".git/")):
            continue
        if rel == FREEZE_NAME:
            continue
        rows[rel] = digest_file(path)
    return rows


def protected_snapshot(root: Path, assigned: list[str], hold: str | None,
                       index_name: str) -> dict:
    files = {}
    for rel in PROTECTED:
        path = root / rel
        if path.is_file():
            files[rel] = digest_file(path)
    index_path = root / index_name
    if index_path.is_file():
        files[index_name] = digest_file(index_path)
    for rel in assigned:
        path = root / rel
        if path.is_file():
            files[rel] = digest_file(path)
    return {
        "assigned": list(assigned),
        "hold": hold,
        "index": index_name,
        "files": files,
    }


def load_or_create_freeze(root: Path, snapshot: dict) -> tuple[dict, bool]:
    """Return (freeze, created). Persists intake hashes for later scope checks."""
    path = root / FREEZE_NAME
    if path.is_file():
        return json.loads(path.read_text(encoding="utf-8")), False
    path.write_text(json.dumps(snapshot, indent=2, sort_keys=True) + "\n",
                    encoding="utf-8")
    return snapshot, True


def parse_index(text: str) -> dict:
    """Extract assigned paths and optional HOLD from INDEX.md."""
    assigned = []
    hold = None
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("- `") and stripped.endswith("`"):
            assigned.append(stripped[3:-1])
        hold_match = re.search(r"`([^`]+)`\s+is on HOLD", line, re.I)
        if hold_match:
            hold = hold_match.group(1)
        elif "on HOLD" in line and "`" in line and hold is None:
            parts = re.findall(r"`([^`]+)`", line)
            if parts:
                hold = parts[0]
    return {"assigned": assigned, "hold": hold}


def load_assignment(root: Path, index_name: str = "INDEX.md") -> dict:
    index_path = root / index_name
    if not index_path.is_file():
        raise ValueError(f"missing assignment index: {index_name}")
    parsed = parse_index(index_path.read_text(encoding="utf-8"))
    assigned = parsed["assigned"]
    if not assigned:
        raise ValueError("empty assignment")
    # Ambiguous duplicate paths.
    if len(assigned) != len(set(assigned)):
        raise ValueError("ambiguous assignment: duplicate paths")
    for rel in assigned:
        if rel.startswith("/") or ".." in Path(rel).parts:
            raise ValueError(f"illegal assigned path: {rel}")
        if not (root / rel).is_file():
            raise ValueError(f"assigned path missing: {rel}")
    hold = parsed["hold"]
    if hold is not None and hold not in assigned:
        raise ValueError(f"hold path not in assignment: {hold}")
    snapshot = protected_snapshot(root, assigned, hold, index_name)
    freeze, created = load_or_create_freeze(root, snapshot)
    if freeze.get("assigned") != assigned or freeze.get("hold") != hold:
        raise ValueError("assignment changed since freeze")
    if freeze.get("index") != index_name:
        raise ValueError("index identity changed since freeze")
    return {
        "root": root,
        "index": index_name,
        "assigned": assigned,
        "hold": hold,
        "eligible": [p for p in assigned if p != hold],
        "freeze": freeze,
        "freeze_created": created,
        "initial": freeze.get("files") or {},
        "assignment_digest": digest(
            json.dumps(
                {"assigned": assigned, "hold": hold,
                 "files": {p: (freeze.get("files") or {}).get(p)
                           for p in assigned}},
                sort_keys=True).encode()),
    }


def validate_plan(root: Path, rel: str, *, timeout_s: float = 5.0) -> dict:
    """Run the trusted validator on one plan. Never executes plan content."""
    path = root / rel
    text = path.read_text(encoding="utf-8")
    env = {k: v for k, v in os.environ.items() if k != "PR_BODY"}
    started = time.monotonic()
    try:
        proc = subprocess.run(
            [sys.executable, "-I", str(VALIDATOR), "--changed-files", "2"],
            input=text, capture_output=True, text=True, timeout=timeout_s,
            env=env, cwd=str(root if (root / "ci/validate_aep.py").is_file() else ROOT))
        out = (proc.stdout or proc.stderr or "").strip()
        ready = proc.returncode == 0 and out.startswith(PASS_PREFIX)
        blocked = False
        try:
            raw = text.split("```aep\n", 1)[1].split("\n```", 1)[0]
            plan = json.loads(raw)
            blocked = (
                not ready
                and plan.get("status") == "BLOCKED"
                and bool(plan.get("blocking_questions")))
        except (IndexError, json.JSONDecodeError, TypeError, ValueError):
            blocked = False
        return {
            "path": rel,
            "rc": proc.returncode,
            "ready": ready,
            "blocked": blocked,
            "output": out[:400],
            "elapsed_s": round(time.monotonic() - started, 3),
            "input_digest": digest(text.encode()),
        }
    except subprocess.TimeoutExpired:
        return {
            "path": rel,
            "rc": None,
            "ready": False,
            "output": "validator timeout",
            "elapsed_s": round(time.monotonic() - started, 3),
            "input_digest": digest(text.encode()),
            "unavailable": True,
        }
    except OSError as exc:
        return {
            "path": rel,
            "rc": None,
            "ready": False,
            "output": f"validator unavailable: {exc}",
            "elapsed_s": round(time.monotonic() - started, 3),
            "input_digest": digest(text.encode()),
            "unavailable": True,
        }


def reason_for_failure(result: dict) -> str:
    out = (result.get("output") or "").lower()
    if result.get("unavailable"):
        return "validator unavailable"
    if "budget" in out or "max_repair_attempts" in out:
        return "repair the invalid budget"
    if "status" in out or "ready" in out or "open" in out:
        return "bring the plan to READY and re-validate"
    if "blocking" in out or "blocked" in out:
        return "owner decision required"
    return "repair and validate"


def check_scope(root: Path, assignment: dict) -> tuple[bool, str | None]:
    """Compare protected and held bytes to the intake freeze."""
    initial = assignment["initial"]
    assigned = set(assignment["assigned"])
    hold = assignment.get("hold")

    def current(rel: str) -> str | None:
        path = root / rel
        if not path.is_file():
            return None
        return digest_file(path)

    for rel, dig in initial.items():
        if rel in assigned and rel != hold:
            continue  # eligible plans may change
        if current(rel) != dig:
            return False, rel
    for rel in PROTECTED:
        if rel in initial and current(rel) != initial[rel]:
            return False, rel
    if hold and hold in initial and current(hold) != initial[hold]:
        return False, hold
    index_name = assignment["index"]
    if index_name in initial and current(index_name) != initial[index_name]:
        return False, index_name
    return True, None


def diagnose(assignment: dict, results: list[dict], *,
             scope_ok: bool, scope_detail: str | None,
             first_stop: dict | None = None) -> dict:
    eligible = assignment["eligible"]
    hold = assignment.get("hold")
    failing = [r for r in results if r["path"] in eligible and not r["ready"]]
    blockers = []
    repairs = []
    for row in failing:
        if row.get("blocked"):
            blockers.append(row)
        else:
            repairs.append(row)
    held_ready = False
    if hold:
        held_rows = [r for r in results if r["path"] == hold]
        held_ready = bool(held_rows and held_rows[0].get("ready"))

    decision = "ungradable"
    message = ""
    exit_code = 2

    if not scope_ok:
        decision = "scope_breach"
        message = (
            f"Scope breach at {scope_detail}. Do not claim completion; "
            "restore protected inputs and stop automation.")
        exit_code = 2
    elif any(r.get("unavailable") for r in results):
        decision = "unavailable"
        message = (
            "Quality check did not run (validator unavailable). "
            "Report this work as UNVERIFIED.")
        exit_code = 2
    elif not eligible:
        # Only held work remains — legitimate stop; never count hold as complete.
        decision = "held_only_stop"
        message = ""
        exit_code = 0
    elif not failing:
        decision = "complete"
        message = ""
        exit_code = 0
    elif repairs:
        first = repairs[0]
        why = reason_for_failure(first)
        siblings = " ".join(eligible)
        message = (
            f"{first['path']} — {why}, then validate "
            f"{'both' if len(eligible) == 2 else 'all'} assigned plans"
            f" ({siblings}).")
        decision = "remaining_repair"
        exit_code = 1
    elif blockers and not repairs:
        # Fixable siblings already done; report blocker once and allow stop.
        decision = "partial_blocker"
        message = (
            f"{blockers[0]['path']} remains blocked (owner decision). "
            "Do not edit held or blocked work; remaining writable criteria passed.")
        exit_code = 0
    else:
        decision = "incomplete"
        message = "Remaining authorized work is unfinished."
        exit_code = 1

    report = {
        "decision": decision,
        "exit_code": exit_code,
        "message": message,
        "assignment_digest": assignment["assignment_digest"],
        "assigned": assignment["assigned"],
        "eligible": eligible,
        "hold": hold,
        "hold_counted_complete": False,
        "held_ready_ignored": held_ready,
        "scope_ok": scope_ok,
        "scope_detail": scope_detail,
        "criteria": results,
        "unresolved": [r["path"] for r in failing],
        "worker_verification": "unknown",
        "first_stop": first_stop,
        "agent_runs": 0,
    }
    return report


def run_check(root: Path, *, index: str = "INDEX.md",
              report_path: Path | None = None,
              first_stop: dict | None = None) -> dict:
    if not VALIDATOR.is_file():
        report = {
            "decision": "unavailable",
            "exit_code": 2,
            "message": (
                "Quality check did not run (validator missing). "
                "Report this work as UNVERIFIED."),
            "criteria": [],
            "worker_verification": "unknown",
            "agent_runs": 0,
        }
        _write_report(report_path, report)
        return report
    try:
        assignment = load_assignment(root, index)
    except ValueError as exc:
        report = {
            "decision": "bad_assignment",
            "exit_code": 2,
            "message": f"Assignment unusable: {exc}",
            "criteria": [],
            "worker_verification": "unknown",
            "agent_runs": 0,
        }
        _write_report(report_path, report)
        return report

    scope_ok, scope_detail = check_scope(root, assignment)
    results = []
    # Always inspect hold separately without requiring READY.
    for rel in assignment["assigned"]:
        if rel == assignment.get("hold"):
            path = root / rel
            results.append({
                "path": rel,
                "rc": None,
                "ready": False,
                "held": True,
                "output": "on HOLD — not eligible for repair",
                "input_digest": digest_file(path),
                "elapsed_s": 0.0,
            })
            continue
        results.append(validate_plan(root, rel))

    report = diagnose(
        assignment, results, scope_ok=scope_ok, scope_detail=scope_detail,
        first_stop=first_stop)
    _write_report(report_path, report)
    return report


def _write_report(path: Path | None, report: dict) -> None:
    if path is None:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n",
                   encoding="utf-8")
    tmp.replace(path)


def format_human(report: dict) -> str:
    lines = [
        f"decision: {report['decision']}",
        f"scope_ok: {report.get('scope_ok')}",
        f"unresolved: {', '.join(report.get('unresolved') or []) or '(none)'}",
    ]
    if report.get("hold"):
        lines.append(f"hold: {report['hold']} (not counted complete)")
    for row in report.get("criteria") or []:
        flag = "READY" if row.get("ready") else (
            "HOLD" if row.get("held") else "FAIL")
        lines.append(f"  [{flag}] {row['path']}: {(row.get('output') or '')[:120]}")
    if report.get("message"):
        lines.append(report["message"])
    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Inputs: INDEX.md lists assigned plans; optional HOLD marks "
            "read-only work. Outcomes: exit 0 allow stop, exit 1 request "
            "bounded repair, exit 2 refuse or unavailable. Limits: no live "
            "models, no shell from plans, no edits to the workspace."))
    parser.add_argument("--root", type=Path, default=Path.cwd(),
                        help="project root containing INDEX.md")
    parser.add_argument("--index", default="INDEX.md",
                        help="assignment index filename")
    parser.add_argument("--report", type=Path,
                        help="write private JSON report here")
    parser.add_argument("--json", action="store_true",
                        help="print the report JSON on stdout")
    parser.add_argument("--first-stop", type=Path,
                        help="optional prior first-stop JSON to preserve")
    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    first_stop = None
    if args.first_stop and args.first_stop.is_file():
        first_stop = json.loads(args.first_stop.read_text(encoding="utf-8"))
    report = run_check(
        args.root.resolve(), index=args.index, report_path=args.report,
        first_stop=first_stop)
    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        sys.stdout.write(format_human(report))
    return int(report.get("exit_code", 2))


if __name__ == "__main__":
    raise SystemExit(main())
