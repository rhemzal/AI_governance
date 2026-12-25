#!/usr/bin/env python3
"""Install the kit's fail-closed Cursor/Grok preToolUse adapter."""

import argparse
from pathlib import Path
import shutil
import subprocess
import sys


def install(source: Path, root: Path) -> None:
    source = source.resolve()
    root = root.resolve()
    adapter_source = source / ".cursor/hooks/kit_pre_tool_use.py"
    adapter_destination = root / ".cursor/hooks/kit_pre_tool_use.py"
    if adapter_source.is_symlink() or not adapter_source.is_file():
        raise SystemExit(f"install-cursor-adapter: required regular file missing: {adapter_source}")
    if adapter_destination.is_symlink():
        raise SystemExit(f"install-cursor-adapter: refusing symlinked adapter: {adapter_destination}")

    adapter_destination.parent.mkdir(parents=True, exist_ok=True)
    if adapter_destination.exists():
        print(f"install-cursor-adapter: keeping existing {adapter_destination}")
    elif adapter_source.resolve() != adapter_destination.resolve():
        shutil.copy2(adapter_source, adapter_destination)
        print(f"install-cursor-adapter: installed {adapter_destination}")

    host_hooks = root / ".cursor/hooks.json"
    kit_hooks = source / ".cursor/hooks.json"
    preserve = source / "governance/experimental/spec_gates/preserve_host_stack.py"
    if preserve.is_symlink() or not preserve.is_file():
        raise SystemExit(f"install-cursor-adapter: required host merger missing: {preserve}")
    subprocess.run(
        [sys.executable, str(preserve), "hooks", str(host_hooks), str(kit_hooks)],
        check=True,
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True, help="Pinned AI_governance root")
    parser.add_argument("--root", type=Path, required=True, help="Adopter project root")
    args = parser.parse_args()
    install(args.source, args.root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
