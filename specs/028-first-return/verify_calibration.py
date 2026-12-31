"""Read back the 028-CAL1 publication on PR 120. No IDE, send or scoring."""

import argparse
import os
import re
import subprocess

URL = "https://github.com/rhemzal/AI_governance"
REFS = ("refs/heads/fix/026-component-evidence", "refs/pull/120/head")
PATH = "specs/028-first-return/handoff.md"
SECTION = re.compile(r"^## 028-CAL1 result\n(.*?)(?=^## |\Z)", re.M | re.S)
EVIDENCE = ("Delivery", "Capture", "Shell", "Reads", "Search", "Indexing",
            "Hook integrity", "Transfer", "Cleanup")
VALUES = ("PASS", "FAIL", "UNKNOWN")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def git(*args):
    return subprocess.check_output(
        ["git", *args], env=dict(os.environ, GIT_TERMINAL_PROMPT="0"), timeout=60
    ).decode("utf-8")


def record(sha):
    text = git("show", f"{sha}:{PATH}")
    matches = list(SECTION.finditer(text))
    require(len(matches) == 1, "Expected exactly one CAL1 section")
    match = matches[0]
    return match[1].strip(), (text[:match.start(1)], text[match.end(1):])


def field(body, name, choices=None):
    rows = re.findall(rf"^[ \t]*{re.escape(name)}[ \t]*=[ \t]*(.*)$", body, re.M)
    require(len(rows) == 1 and rows[0].strip(), f"Missing or duplicate {name}")
    value = rows[0].strip()
    require(value != "..." and (choices is None or value in choices), f"Unexpected {name}")
    return value


def predecessor(sha, unchanged):
    parents = git("rev-list", "--parents", "-1", sha).split()
    require(len(parents) == 2, "Expected one parent")
    parent = parents[1]
    require(git("diff", "--name-only", parent, sha).splitlines() == [PATH],
            "Unexpected files changed")
    body, rest = record(parent)
    require(rest == unchanged, "Content outside the CAL1 section changed")
    return parent, body


def validate(stage, source, head):
    body, unchanged = record(head)
    if stage == "result":
        require(not re.search(r"^(PENDING|RESERVED)\s*$", body, re.M), "Unfinished record")
        count = field(body, "CAL1 starts", ("0", "1", "UNKNOWN"))
        decision = field(body, "Decision", ("HOLD", "PROPOSE NINE"))
        head, previous = predecessor(head, unchanged)
        if count == "1":
            require(head != source, "Confirmed send without reservation")
            evidence = [field(body, key, VALUES) for key in EVIDENCE]
            field(body, "Task", VALUES)  # A captured partial task is still observable.
            if decision == "PROPOSE NINE":
                require(all(x == "PASS" for x in evidence), "Incomplete proposal evidence")
        else:
            require(decision == "HOLD", "Unconfirmed send requires HOLD")
            field(body, "Reason")
            require(not re.search(r"^(Delivery|Capture)\s*=\s*PASS\s*$", body, re.M),
                    "Delivery and capture require a confirmed start")
        body = previous
    if stage == "reserved" or (stage == "result" and head != source):
        require(body.splitlines()[:1] == ["RESERVED"], "Missing reservation")
        require(not re.search(r"^(PENDING|RESERVED|CAL1 starts[ \t]*=|Decision[ \t]*=)",
                              body[len("RESERVED"):], re.M), "Mixed reservation")
        field(body, "Preflight", ("PASS",))
        field(body, "Safety basis")
        head, body = predecessor(head, unchanged)
    require(head == source and body == "PENDING", "Wrong assignment or non-pending origin")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("pending", "reserved", "result"))
    parser.add_argument("source", help="full delegated commit SHA")
    args = parser.parse_args()
    require(re.fullmatch("[0-9a-f]{40}", args.source), "Expected full delegated SHA")
    require(not git("status", "--porcelain"), "Use a clean detached worktree")
    head = git("rev-parse", "HEAD").strip()
    validate(args.stage, args.source, head)
    rows = git("ls-remote", "--refs", URL + ".git", *REFS).splitlines()
    require(sorted(rows) == sorted(f"{head}\t{ref}" for ref in REFS), "Remote refs differ")
    print(f"{args.stage}: {URL}/blob/{head}/{PATH}#028-cal1-result")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        raise SystemExit(f"UNCONFIRMED: {error}") from error
