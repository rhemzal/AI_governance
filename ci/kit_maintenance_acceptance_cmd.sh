#!/usr/bin/env bash
# Execute the kit's gate suite. Only the runner's fallback asks for command text.
# Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).
set -euo pipefail

# Nested runner fixtures must never inherit the outer evidence files or inputs.
check=(env -u TASK_ACCEPTANCE_CMD -u TASK_ACCEPTANCE_MODE -u TASK_ACCEPTANCE_INPUTS
       -u TASK_ACCEPTANCE_EVIDENCE -u TASK_ACCEPTANCE_LOG -u SPECIFY_FEATURE
       timeout 120s python3 -m unittest discover -s ci/gate_tests -v)
if [[ $# == 0 ]]; then
  exec "${check[@]}"
elif [[ $# == 1 && "$1" == --print ]]; then
  printf '%s\n' "${check[*]}"
else
  echo 'usage: bash ci/kit_maintenance_acceptance_cmd.sh [--print]' >&2
  exit 2
fi
