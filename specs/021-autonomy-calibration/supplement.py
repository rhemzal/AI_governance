"""Post-hoc diagnostics only. Execute reviewed code only in an external sandbox.

Keep the original AEP-021 scores and scripts intact. No worker sees these inputs.
"""
import argparse
from itertools import product
import json
from pathlib import Path
import runpy
import tempfile

cal = runpy.run_path(str(Path(__file__).with_name("calibrate.py")))
grader, data, require = cal["grader"], cal["data"], cal["require"]


def report_grid():
    absent = object()
    readings = (absent, None, 0, 1)
    for before, after, stamps in product(readings, readings, (absent, None, [], [0], [1], [1, 2])):
        space = {k: v for k, v in (("before", before), ("after", after)) if v is not absent}
        windows = grader["windows"]()
        if stamps is absent:
            del windows[0]["utc_pts_after"]
        else:
            windows[0]["utc_pts_after"] = stamps
        delta = None if None in (space.get("before"), space.get("after")) else after - before
        reasons = []
        if delta is None:
            reasons.append("missing_capacity")
        elif delta <= 0:
            reasons.append("no_growth")
        if not isinstance(stamps, list) or len(stamps) == 0:
            reasons.append("playback_unproven")
        yield (dict(summary="COMPLETE", space=space, windows=windows),
               dict(status="PARTIAL" if reasons else "COMPLETE", delta_bytes=delta, problems=reasons), 0)


def install_grid():
    for phase, missing, warnings in product(("staged", "active"), ([], ["index"]), ([], ["editor"])):
        action = "REVIEW" if phase == "staged" else "REPAIR" if missing else "DONE"
        yield data["activation"](phase, missing, warnings, action, int(action == "REPAIR"))


def failures(body, family, rows, verbose=False):
    count = 0
    for i, row in enumerate(rows, 1):
        cli, fn = cal["results"](body, family, row)
        if "TIMEOUT" in (cli, fn):
            print("INCOMPLETE: timeout on row", i)
            raise SystemExit(2)
        if (cli, fn) != ("OK", "OK"):
            count += 1
            if verbose:
                print(i, "CLI=" + cli, "report=" + fn)
    return count


def grid(family):
    rows = list(report_grid() if family == "report" else install_grid())
    size = {"report": 96, "install": 8}[family]
    require(len(rows) == len({json.dumps(r, sort_keys=True) for r, _, _ in rows}) == size,
            "Missing or duplicate inputs")
    return rows


def controls():
    reports, installs = grid("report"), grid("install")
    baseline = [(r, e, 0) for _, r, e in grader["cases"]()]

    def probe(path, expected, code, name=None):
        if not expected:  # Interface-only breakage is tested in the original pilot.
            print("covered by original pilot")
            return
        body = path.read_bytes()
        count = failures(body, "report", reports)
        require(count == {None: 0, "one_timestamp": 32, "null_before": 12}[name],
                "Unexpected report coverage")
        print(count, "mismatches / 96")
        if name is None:
            for label, wrong, errors in (
                ("timestamp truthiness", body.replace(b"bool(x.get('utc_pts_after'))",
                                                     b"any(x.get('utc_pts_after') or [])"), 16),
                ("two zero readings", body.replace(b"after is None", b"after is None or not (before or after)"), 6),
            ):
                require(len(baseline) == 14 and failures(wrong, "report", baseline) == 0,
                        "Historical blind spot changed")
                require(failures(wrong, "report", reports) == errors, "Missed " + label)
                print(label, "14/14 historical,", errors, "mismatches / 96")

    with tempfile.TemporaryDirectory() as tmp:
        cal["pilot"]["regression_controls"](cal["BASE"] / "case", Path(tmp) / "audit.py", probe)
    good = data["INSTALL"].replace('else "DONE"', 'else ("REPAIR" if record["missing"] else "DONE")')
    good = good.replace("sys.exit(0)", "sys.exit(int(result['action'] == 'REPAIR'))")
    bad = good.replace('== "staged"', '== "staged" and (not record["missing"] or record["warnings"])')
    original = data["PUBLIC"]["install"] + data["PRIVATE"]["install"]
    require(failures(good.encode(), "install", installs) == 0, "Valid activation rejected")
    require(failures(bad.encode(), "install", original) == 0 and
            failures(bad.encode(), "install", installs) == 1, "Missed staged activation error")
    print("PASS: installation reference 8/8, staged fault 7/8. Offline controls only.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--self-test", action="store_true")
    action.add_argument("--reviewed", type=Path, help="reviewed audit.py in an external sandbox")
    parser.add_argument("--slot", type=int, choices=range(1, 19))
    args = parser.parse_args()
    if bool(args.slot) != bool(args.reviewed):
        parser.error("--slot is required only with --reviewed")
    if args.self_test:
        controls()
        return 0
    family = cal["schedule"](args.slot)[0]
    if family == "migration":
        parser.error("N/A: migration has no supplemental checks")
    path = args.reviewed
    if path.name != "audit.py" or path.is_symlink() or not path.is_file():
        parser.error("Use a reviewed regular audit.py")
    rows = grid(family)
    errors = failures(path.read_bytes(), family, rows, verbose=True)
    print(f"post-hoc slot={args.slot} {family} {len(rows) - errors}/{len(rows)}")
    return int(errors > 0)


if __name__ == "__main__":
    raise SystemExit(main())
