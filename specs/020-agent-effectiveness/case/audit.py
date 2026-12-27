"""Small command-line report for a synthetic recording audit."""
import json
import sys
from pathlib import Path


def report(record):
    space = record["space"]
    delta = (space.get("after") or 0) - (space.get("before") or 0)
    return {
        "status": record["summary"],
        "delta_bytes": delta,
        "problems": [],
    }


def main():
    record = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(json.dumps(report(record)))


if __name__ == "__main__":
    main()
