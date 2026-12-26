#!/usr/bin/env bash
# Both maintainer jobs run the same gate tests in a fresh checkout.
set -euo pipefail
: "${GITHUB_PATH:?This setup step requires a GitHub Actions runner}"

# The resume regression uses this path directly. The engine probe imports
# specify_cli from the interpreter that runs unittest discovery.
venv="$PWD/.tools/specify-venv"
version=1.5.1
python3 -m venv "$venv"
"$venv/bin/python" -m pip install --no-input --disable-pip-version-check --quiet "specify-cli==$version"
"$venv/bin/python" -I - "$version" <<'PY'
import sys
from importlib.metadata import version
from specify_cli.workflows.engine import WorkflowEngine

installed = version("specify-cli")
if installed != sys.argv[1]:
    sys.exit(f"Expected specify-cli {sys.argv[1]}, got {installed}")
print(f"Verified specify-cli {installed} ({WorkflowEngine.__name__})")
PY
echo "$venv/bin" >> "$GITHUB_PATH"
