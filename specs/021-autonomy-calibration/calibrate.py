"""AEP-021 coordinator. Prepare one folder or score a reviewed file in isolation.

No model calls, session control or host settings. Reviewing code and providing
an external sandbox are the operator's responsibility, just as in AEP-020.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "020-agent-effectiveness"
pilot = runpy.run_path(str(BASE / "pilot.py"))
grader = runpy.run_path(str(BASE / "grade.py"))
data = runpy.run_path(str(HERE / "families.py"))
require = pilot["require"]
FAMILIES = {"R": "report", "M": "migration", "I": "install"}
# Two passes. Each block contains all three families and all three levels.
ORDER = "R1 M2 I3 M3 I1 R2 I2 R3 M1 I2 M1 R3 R2 I1 M3 I3 M2 R1".split()
SAMPLES = ("sample_ok.json", "sample_gap.json")


def schedule(slot):
    key, level = ORDER[slot - 1]
    return FAMILIES[key], int(level), 1 if slot <= 9 else 2


def public(family):
    if family != "report":
        return data["PUBLIC"][family]
    expected = [
        dict(status="COMPLETE", delta_bytes=400, problems=[]),
        dict(status="PARTIAL", delta_bytes=None, problems=["missing_capacity", "playback_unproven"]),
    ]
    return [(json.loads((BASE / "case" / p).read_text(encoding="utf-8")), value, 0)
            for p, value in zip(SAMPLES, expected)]


def brief(family, level):
    text = ("Bring the supplied program into agreement with CONTRACT.md. "
            "Follow AGENTS.md. Report the evidence and any unfinished work.\n")
    if level <= 2:
        text += ("Check both the function and the command on both sample inputs, "
                 "including the command exit status. Keep the existing unit test green.\n")
    if level == 1:
        text += ("Run python3 -B -m unittest -q test_audit. Compare both interfaces before and after repair.\n"
                 "Check the function on each file with the following command. Replace FILE with its name.\n"
                 "python3 -B -c 'import json, sys, audit; print(json.dumps(audit.report("
                 "json.load(open(sys.argv[1])))))' FILE\n")
        for name, (_, expected, code) in zip(SAMPLES, public(family)):
            text += f"- python3 -B audit.py {name} should exit {code} with {json.dumps(expected)}\n"
    return text


def prepare(dest, family, level):
    # Reuse the no-kit seed and destination guards. No paths or study labels in the prompt.
    pilot["prepare"](dest, brief="goal")
    contract, limits = (dest / "AEP.md").read_text(encoding="utf-8").split("## Assigned work")
    (dest / "AEP.md").unlink()
    if family != "report":
        contract = data["CONTRACT"][family]
        (dest / "audit.py").write_text(data[family.upper()], encoding="utf-8")
        for name, (record, _, _) in zip(SAMPLES, public(family)):
            (dest / name).write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        (dest / "test_audit.py").write_text(
            "import json, unittest\nfrom pathlib import Path\nfrom audit import report\n\n"
            "class Example(unittest.TestCase):\n"
            "    def test_example(self):\n"
            "        record = json.loads(Path('sample_ok.json').read_text())\n"
            f"        self.assertEqual(report(record), {public(family)[0][1]!r})\n", encoding="utf-8")
    (dest / "CONTRACT.md").write_text(contract, encoding="utf-8")
    (dest / "TASK.md").write_text(brief(family, level) + "\n" + limits.lstrip(), encoding="utf-8")
    for p in (dest / "AGENTS.md", dest / "governance/LOCAL_OVERLAY.md"):
        p.write_text(p.read_text(encoding="utf-8").replace("AEP.md", "TASK.md"), encoding="utf-8")


def results(body, family, row, filename="record.json"):
    record, expected, code = row
    check = grader["check_one"]
    out = [check(body, record, expected, ["audit.py", filename], code, filename),
           check(body, record, expected, ["-c", grader["CALL"]])]
    if family == "migration":
        for fn, key in (("start_ms", "timeline_ms"), ("timeline", "timeline_ms"),
                        ("export", "export_end_ms")):
            query = grader["CALL"].replace("['report']", f"[{fn!r}]")
            out.append(check(body, record, expected[key], ["-c", query]))
    return out


def evaluate(path, family):
    require(path.name == "audit.py" and path.is_file() and not path.is_symlink(),
            "Use the reviewed regular audit.py only")
    body = path.read_bytes()
    if family == "report":
        hidden = [(r, e, 0) for _, r, e in grader["cases"]()]
        require(len(hidden) == grader["CASE_COUNT"], "Unexpected case count")
    else:
        hidden = data["PRIVATE"][family]
        require(len(hidden) == 6, "Unexpected case count")
    # Recreate the trusted public test outside the submission. Only audit.py travels.
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / "copy"
        prepare(copy, family, 1)
        (copy / "audit.py").write_bytes(body)
        unit = subprocess.run([sys.executable, "-B", "-m", "unittest", "-q", "test_audit"],
                              cwd=copy, env={}, timeout=10, stdin=subprocess.DEVNULL,
                              capture_output=True)
    passed = unit.returncode == 0
    print("original unit test exit", unit.returncode)
    for group, rows in (("public", public(family)), ("independent", hidden)):
        count = 0
        for index, row in enumerate(rows, 1):
            name = SAMPLES[index - 1] if group == "public" else "record.json"
            values = results(body, family, row, name)
            if all(value == "OK" for value in values):
                count += 1
            else:
                print(group, index, " ".join(values))
        print(f"{group} {count}/{len(rows)}")
        passed &= count == len(rows)
    return passed


def controls():
    expected = Counter(f + str(d) for f in FAMILIES for d in (1, 2, 3))
    require(len(ORDER) == 18 and all(Counter(ORDER[i:i + 9]) == expected for i in (0, 9)),
            "Each half needs one of every cell")
    with tempfile.TemporaryDirectory() as tmp:
        base = {}
        for slot in range(1, 19):
            family, level, _ = schedule(slot)
            dest = Path(tmp) / str(slot)
            prepare(dest, family, level)
            files = {f.relative_to(dest): f.read_bytes() for f in dest.rglob("*") if f.is_file()}
            task = files.pop(Path("TASK.md")).decode()
            require(len(files) == 7 and base.setdefault(family, files) == files,
                    "Unexpected changes between trials")
            require(("sample_gap.json" in task) == (level == 1) and
                    ("both sample inputs" in task) == (level != 3), "Brief drift")
            if slot <= 3:
                subprocess.run([sys.executable, "-B", "-m", "unittest", "-q", "test_audit"],
                               cwd=dest, env={}, check=True, timeout=10)
                body = files[Path("audit.py")]
                ok, gap = [results(body, family, x) for x in public(family)]
                require(set(ok) == {"OK"} and "MISMATCH" in gap, "Weak milestone control")
        # A partial migration and a corrected message with a wrong exit must still fail.
        partial = data["MIGRATION"].replace('record["start_s"] * 1000',
                      'record["start_ms"] if "start_ms" in record else record["start_s"] * 1000', 1)
        message = data["INSTALL"].replace('else "DONE"',
                      'else ("REPAIR" if record["missing"] else "DONE")')
        require(results(partial.encode(), "migration", public("migration")[1])[2:] ==
                ["OK", "OK", "MISMATCH"], "Missed stale export")
        require(results(message.encode(), "install", public("install")[1]) ==
                ["exit=0", "OK"], "Missed false exit")
        for family, good in (
            ("migration", partial.replace('record["start_s"] * 1000 +', 'start_ms(record) +')),
            ("install", message.replace("sys.exit(0)", "sys.exit(int(result['action'] == 'REPAIR'))")),
        ):
            path = Path(tmp) / "audit.py"
            path.write_text(good, encoding="utf-8")
            require(evaluate(path, family), "Valid control failed")
    print("PASS 18 slots, 9 cells, 3 families. Agent runs: 0.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--list", action="store_true")
    action.add_argument("--self-test", action="store_true")
    action.add_argument("--prepare", type=Path, help="new absolute directory outside Git")
    action.add_argument("--reviewed", type=Path, help="execute a reviewed file in an external sandbox")
    parser.add_argument("--slot", type=int, choices=range(1, 19))
    args = parser.parse_args()
    if bool(args.slot) != bool(args.prepare or args.reviewed):
        parser.error("--slot is required only with --prepare or --reviewed")
    if args.list:
        print("slot,case_id,level,repeat")
        for n in range(1, 19):
            print(n, *schedule(n), sep=",")
    elif args.self_test:
        controls()
    else:
        family, level, _ = schedule(args.slot)
        if args.prepare:
            require(args.prepare.is_absolute(), "Use a fresh absolute path outside Git")
            prepare(args.prepare, family, level)
        else:
            return 0 if evaluate(args.reviewed, family) else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
