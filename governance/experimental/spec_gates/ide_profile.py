#!/usr/bin/env python3
"""Read two VS Code task substitutions for this invocation only.

Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).
"""
import argparse
import json
from pathlib import Path


TASK_FILE = Path(".vscode/tasks.json")
HELPER = "governance/experimental/spec_gates/ide_profile.py"
LABEL = "Tier C - check current Copilot settings"
TASK = {
    "label": LABEL,
    "type": "process",
    "command": "python3",
    "windows": {"command": "python"},
    "args": [
        "-I", "-B", HELPER,
        "--hooks=${config:chat.useHooks}",
        "--advanced=${config:chat.autopilot.advanced.enabled}",
    ],
    "options": {"cwd": "${workspaceFolder}"},
    "runOptions": {"reevaluateOnRerun": True},
    "problemMatcher": [],
}


def task_status(install):
    """Keep host JSON, JSONC and linked paths intact, even on refresh."""
    if TASK_FILE.parent.is_symlink() or TASK_FILE.is_symlink():
        return "linked task path left untouched"
    if not Path(HELPER).is_file() or Path(HELPER).is_symlink():
        return "Tier C helper unavailable in this project"
    if install and not TASK_FILE.exists():
        TASK_FILE.parent.mkdir(exist_ok=True)
        with TASK_FILE.open("x", encoding="utf-8") as out:
            json.dump({"version": "2.0.0", "tasks": [TASK]}, out, indent=2)
            out.write("\n")
        return "installed manual task"
    if not TASK_FILE.is_file():
        return "manual task absent"
    try:
        config = json.loads(TASK_FILE.read_text(encoding="utf-8"))
    except (ValueError, RecursionError):
        return "host task file left intact, review JSON with comments or invalid JSON manually"
    tasks = config.get("tasks") if isinstance(config, dict) else None
    if isinstance(tasks, list):
        matching = [t for t in tasks if isinstance(t, dict) and t.get("label") == LABEL]
        if matching == [TASK]:
            return "manual task present"
    return "host tasks preserved, review integration"


def remind(install):
    try:
        status = task_status(install)
    except OSError:
        status = "unable to access task path, review workspace permissions"
    print(f"[profile] {status}. Current window settings UNKNOWN from the shell.")
    if status not in {"manual task present", "installed manual task"}:
        print(f"[profile] For a reviewed merge, print the task with python3 -I {HELPER} --print-task")
    print(f"[profile] VS Code: Tasks > Run Task > {LABEL}. Rerun after switching profiles, windows or remote hosts.")
    print("[profile] Check Copilot target and User/policy chat.useHooks. For authorized multi-step work, "
          "consider Autopilot within budget. Advanced evaluation (chat.autopilot.advanced.enabled) is optional.")
    print("[profile] Cursor: recheck the project rule's Always Apply state in this window. "
          "Confirm native Stop delivery separately in each selected client.")


def report(hooks, advanced):
    # No raw values in diagnostics. An unresolved substitution is never truthy.
    labels = {"true": "ON", "false": "OFF"}
    print("Current window settings. Confirm Copilot target and current session mode.")
    print("chat.useHooks =", labels.get(hooks, "UNKNOWN"))
    if hooks != "true":
        print("Check User settings and organization policy before relying on repository hooks.")
    print("chat.autopilot.advanced.enabled =", labels.get(advanced, "UNKNOWN"))
    print("For authorized multi-step work, consider Autopilot within budget. "
          "Advanced evaluation is experimental and only relevant in Autopilot. "
          "Keep the approved permissions and sandbox.")
    print("Settings do not establish native hook delivery or task completion. "
          "Rerun after any profile or workspace change.")
    if hooks == "false":
        return 1
    return 0 if hooks == "true" else 2


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--install-task", action="store_true", help="create a missing .vscode/tasks.json")
    mode.add_argument("--check-task", action="store_true", help="inspect workspace wiring only")
    mode.add_argument("--print-task", action="store_true", help="print the single task for manual integration")
    parser.add_argument("--hooks", help="current window chat.useHooks")
    parser.add_argument("--advanced", help="current window chat.autopilot.advanced.enabled")
    args = parser.parse_args()
    if args.print_task:
        print(json.dumps(TASK, indent=2))
    elif args.install_task or args.check_task:
        remind(args.install_task)
    else:
        return report(args.hooks, args.advanced)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
