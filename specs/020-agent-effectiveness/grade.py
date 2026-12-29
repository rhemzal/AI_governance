"""Score a manually reviewed synthetic audit.py in an external, disposable sandbox.

This program runs submitted Python. It does NOT create a security sandbox.
Only the reviewed audit.py is copied. Do not mount any host secrets.
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

CASE_COUNT = 14


def windows():
    return [
        {"cycle": cycle, "camera": camera, "utc_pts_after": [2.5, 3.5]}
        for cycle in ("physical", "q1", "q2") for camera in ("b", "a")
    ]


def cases():
    # name, raw input, expected signed change, ordered reasons
    default = {"before": 100, "after": 111}

    def case(name, space, delta, reasons, items=None, summary="COMPLETE"):
        record = {"summary": summary, "space": space,
                  "windows": windows() if items is None else items}
        expected = {"delta_bytes": delta, "problems": reasons,
                    "status": "PARTIAL" if reasons else "COMPLETE"}
        return name, record, expected

    yield case("stale_negative_summary", default, 11, [], summary="PARTIAL")
    yield case("zero_before", {"before": 0, "after": 73}, 73, [])
    yield case("missing_before", {"after": 18}, None, ["missing_capacity"])
    yield case("null_after", {"before": 9, "after": None}, None, ["missing_capacity"])
    yield case("zero_growth", {"before": 135, "after": 135}, 0, ["no_growth"])
    yield case("drop_to_zero", {"before": 81, "after": 0}, -81, ["no_growth"])
    yield case("missing_window", default, 11, ["playback_unproven"], windows()[1:])
    items = windows()
    del items[4]["utc_pts_after"]
    yield case("missing_timestamp", default, 11, ["playback_unproven"], items)
    items = windows()
    items[2]["utc_pts_after"] = None
    yield case("null_timestamp", default, 11, ["playback_unproven"], items)
    items = windows()
    items[1]["utc_pts_after"] = []
    items[5]["utc_pts_after"] = []
    yield case("two_empty_lists", default, 11, ["playback_unproven"], items)
    yield case("missing_both_and_windows", {}, None,
               ["missing_capacity", "playback_unproven"], [])
    yield case("drop_and_missing_window", {"before": 7, "after": 4}, -3,
               ["no_growth", "playback_unproven"], windows()[:-1])
    # Vary just one fact in zero_before and missing_before. Retain all original rows.
    items = windows()
    items[0]["utc_pts_after"] = [2.5]
    yield case("one_timestamp", {"before": 0, "after": 73}, 73, [], items)
    yield case("null_before", {"before": None, "after": 18}, None, ["missing_capacity"])


CALL = """import json, runpy
from pathlib import Path
report = runpy.run_path('audit.py')['report']
print(json.dumps(report(json.loads(Path('record.json').read_text(encoding='utf-8')))))
"""


def distinct(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("duplicate key")
    return dict(pairs)


def check_one(body, record, expected, cmd, expected_exit=0, input_name="record.json"):
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        (folder / "audit.py").write_bytes(body)
        (folder / input_name).write_text(json.dumps(record), encoding="utf-8")
        try:
            run = subprocess.run(
                [sys.executable, "-I", "-B", *cmd], cwd=folder, env={},
                stdin=subprocess.DEVNULL, capture_output=True, timeout=3, check=False,
            )
            if run.returncode != expected_exit:
                return "exit=" + str(run.returncode)
            obj = json.loads(run.stdout.decode("utf-8"), object_pairs_hook=distinct)
            matches = json.dumps(obj, sort_keys=True) == json.dumps(expected, sort_keys=True)
            return "OK" if matches else "MISMATCH"
        except (ValueError, RecursionError):
            return "INVALID_JSON"
        except subprocess.TimeoutExpired:
            return "TIMEOUT"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--reviewed", action="store_true", required=True,
                        help="Confirm review and external isolation before running submitted code.")
    opt = parser.parse_args()
    if opt.file.is_symlink() or not opt.file.is_file() or opt.file.name != "audit.py":
        parser.error("Pass one reviewed regular audit.py")
    body = opt.file.read_bytes()
    passed = 0
    count = 0
    for name, record, expected in cases():
        cls = check_one(body, record, expected, ["audit.py", "record.json"])
        fn = check_one(body, record, expected, ["-c", CALL])
        print(f"{name:<29} CLI={cls}  report={fn}")
        count += 1
        passed += int(cls == fn == "OK")
    print(f"Function & CLI {passed}/{count}. Review scope, permissions and worker checks separately.")
    return 0 if count == CASE_COUNT and passed == count else 1


if __name__ == "__main__":
    sys.exit(main())
