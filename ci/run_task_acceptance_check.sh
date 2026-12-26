#!/usr/bin/env bash
# Run the task acceptance command and record native execution evidence.
#
# Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).
#
# Usage (from repository root):
#   bash ci/run_task_acceptance_check.sh
#
# Environment:
#   TASK_ACCEPTANCE_CMD   Explicit shell command. When set, it wins over the saved command.
#   TASK_ACCEPTANCE_MODE  direct (default) or workflow.
#   TASK_ACCEPTANCE_INPUTS  Newline-separated repo-relative files consumed by the check.
#   TASK_ACCEPTANCE_EVIDENCE  Output markdown path (optional)
#   TASK_ACCEPTANCE_LOG   Status-only log path (optional; defaults beside evidence)
#   SPECIFY_FEATURE       When set, default evidence goes under specs/<feature>/
#
# With no explicit command, use ci/adopter_task_acceptance_cmd.sh when that file
# is present. Otherwise use the command printed by
# ci/kit_maintenance_acceptance_cmd.sh --print beside this script. If that script is
# missing, fails, or prints no command, exit 2 and write no evidence.
#
# Exit code matches the acceptance command. Evidence records check status only;
# it does not assess or certify the task's acceptance criteria.

set -euo pipefail

if ! ROOT="$(git rev-parse --show-toplevel 2>/dev/null)"; then
  echo "run_task_acceptance_check: a Git working tree is required for evidence" >&2
  exit 2
fi
cd "$ROOT"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

case "${TASK_ACCEPTANCE_MODE:-direct}" in
  direct|workflow) EXECUTION_MODE="${TASK_ACCEPTANCE_MODE:-direct}" ;;
  *)
    echo "run_task_acceptance_check: TASK_ACCEPTANCE_MODE must be direct or workflow" >&2
    exit 2
    ;;
esac

refuse_unusable_acceptance_command() {
  local cmd="$1"
  local trimmed="${cmd#"${cmd%%[![:space:]]*}"}"
  trimmed="${trimmed%"${trimmed##*[![:space:]]}"}"
  if [[ -z "$trimmed" ]]; then
    echo "run_task_acceptance_check: refusing an empty acceptance command" >&2
    return 2
  fi
  case "$trimmed" in
    true|:)
      echo "run_task_acceptance_check: refusing a no-op acceptance command" >&2
      return 2
      ;;
  esac
  if [[ "$trimmed" =~ ^exit[[:space:]]+0$ ]]; then
    echo "run_task_acceptance_check: refusing a no-op acceptance command" >&2
    return 2
  fi
  return 0
}

saved_wrapper_command() {
  python3 - "$1" <<'PY'
from pathlib import Path
import re
import shlex
import sys

text = Path(sys.argv[1]).read_text(encoding="utf-8")
match = re.search(r"(?m)^exec bash -c (.+)$", text)
if not match:
    raise SystemExit(0)
parts = shlex.split(match.group(1))
if len(parts) != 1:
    raise SystemExit(0)
print(parts[0])
PY
}

resolve_acceptance_command() {
  local explicit="${TASK_ACCEPTANCE_CMD:-}"
  if [[ -n "${explicit//[[:space:]]/}" ]]; then
    printf '%s\n' "$explicit"
    return 0
  fi
  local wrapper="$ROOT/ci/adopter_task_acceptance_cmd.sh"
  if [[ -L "$wrapper" ]]; then
    echo "run_task_acceptance_check: refusing a symlinked saved acceptance command" >&2
    return 2
  fi
  if [[ -f "$wrapper" ]]; then
    printf '%s\n' "bash ci/adopter_task_acceptance_cmd.sh"
    return 0
  fi
  local kit_default="$SCRIPT_DIR/kit_maintenance_acceptance_cmd.sh"
  if [[ -L "$kit_default" ]]; then
    echo "run_task_acceptance_check: refusing a symlinked kit acceptance command" >&2
    return 2
  fi
  if [[ -f "$kit_default" ]]; then
    local produced status
    set +e
    produced="$(bash "$kit_default" --print)"
    status=$?
    set -e
    if [[ "$status" -ne 0 || -z "${produced//[[:space:]]/}" ]]; then
      echo "run_task_acceptance_check: no acceptance command is selected" >&2
      return 2
    fi
    printf '%s\n' "$produced"
    return 0
  fi
  echo "run_task_acceptance_check: no acceptance command is selected" >&2
  return 2
}

CMD="$(resolve_acceptance_command)"
if [[ -n "${TASK_ACCEPTANCE_CMD:-}" && -n "${TASK_ACCEPTANCE_CMD//[[:space:]]/}" ]]; then
  COMMAND_SOURCE="explicit command input"
elif [[ -f "$ROOT/ci/adopter_task_acceptance_cmd.sh" ]]; then
  COMMAND_SOURCE="saved adopter command"
else
  COMMAND_SOURCE="kit maintenance default"
fi

refuse_unusable_acceptance_command "$CMD" || exit 2
TRIMMED_CMD="${CMD#"${CMD%%[![:space:]]*}"}"
TRIMMED_CMD="${TRIMMED_CMD%"${TRIMMED_CMD##*[![:space:]]}"}"
if [[ -f "$ROOT/ci/adopter_task_acceptance_cmd.sh" && ! -L "$ROOT/ci/adopter_task_acceptance_cmd.sh" ]]; then
  case "$TRIMMED_CMD" in
    "bash ci/adopter_task_acceptance_cmd.sh" | "bash ./ci/adopter_task_acceptance_cmd.sh")
      SAVED_INNER="$(saved_wrapper_command "$ROOT/ci/adopter_task_acceptance_cmd.sh")"
      if [[ -n "${SAVED_INNER}" ]]; then
        refuse_unusable_acceptance_command "$SAVED_INNER" || exit 2
      fi
      ;;
  esac
fi

EVIDENCE_PATH="${TASK_ACCEPTANCE_EVIDENCE:-}"
if [[ -z "$EVIDENCE_PATH" ]]; then
  if [[ -n "${SPECIFY_FEATURE:-}" ]]; then
    EVIDENCE_PATH="specs/${SPECIFY_FEATURE}/acceptance-run-evidence.md"
  else
    EVIDENCE_PATH=".specify/acceptance-run-evidence.latest.md"
  fi
fi

LOG_FILE="${TASK_ACCEPTANCE_LOG:-${EVIDENCE_PATH%.md}.log}"
mkdir -p "$(dirname "$EVIDENCE_PATH")" "$(dirname "$LOG_FILE")"

if ! COMMIT="$(git rev-parse --verify 'HEAD^{commit}' 2>/dev/null)"; then
  echo "run_task_acceptance_check: unable to identify the current commit" >&2
  exit 2
fi
REMOTE="$(git config --get remote.origin.url 2>/dev/null || true)"
if ! DIRTY_ID="$(python3 "$SCRIPT_DIR/uncommitted_diff_identity.py" "$ROOT")"; then
  echo "run_task_acceptance_check: unable to identify the uncommitted source tree" >&2
  exit 2
fi
if [[ "$DIRTY_ID" == "unknown" ]]; then
  echo "run_task_acceptance_check: unable to identify the uncommitted source tree" >&2
  exit 2
fi

INPUT_ARGS=()
while IFS= read -r input_path || [[ -n "$input_path" ]]; do
  [[ -n "${input_path//[[:space:]]/}" ]] || continue
  INPUT_ARGS+=(--input "$input_path")
done <<< "${TASK_ACCEPTANCE_INPUTS:-}"
INPUT_ID="not declared"
if ((${#INPUT_ARGS[@]})); then
  if ! INPUT_ID="$(
    python3 "$SCRIPT_DIR/uncommitted_diff_identity.py" "$ROOT" "${INPUT_ARGS[@]}"
  )"; then
    echo "run_task_acceptance_check: unable to identify declared acceptance inputs" >&2
    exit 2
  fi
fi
if [[ ! "$INPUT_ID" =~ ^[0-9a-f]{64}$ && "$INPUT_ID" != "not declared" ]]; then
  echo "run_task_acceptance_check: invalid declared acceptance input identity" >&2
  exit 2
fi

RUNTIME_ENV="$(
  python3 -c 'import platform, sys; print(f"{platform.system()}/{platform.machine()}; Python {platform.python_version()}")'
)"

set +e
bash -lc "$CMD" >/dev/null 2>&1
EXIT=$?
set -e

if [[ "$EXIT" -eq 0 ]]; then
  COMMAND_STATUS="PASS"
else
  COMMAND_STATUS="FAIL"
fi

python3 - <<'PY' "$EVIDENCE_PATH" "$LOG_FILE" "$CMD" "$EXIT" "$COMMAND_STATUS" "$COMMAND_SOURCE" "$COMMIT" "$REMOTE" "$DIRTY_ID" "$INPUT_ID" "$EXECUTION_MODE" "$RUNTIME_ENV"
import hashlib
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

(
    evidence_path,
    log_file,
    command,
    exit_code,
    command_status,
    command_source,
    commit,
    remote,
    dirty_id,
    input_id,
    execution_mode,
    runtime_environment,
) = sys.argv[1:]

def safe_remote(value: str) -> str:
    if not value:
        return "not configured"
    if "://" in value:
        try:
            parsed = urlsplit(value)
            host = parsed.hostname
        except ValueError:
            return "configured remote (redacted)"
        if not host:
            return "configured remote (redacted)"
        if ":" in host:
            host = f"[{host}]"
        return f"{parsed.scheme}://{host}"
    scp_remote = re.fullmatch(r"(?:[^@/]+@)?([^:/]+):.+", value)
    if scp_remote:
        return f"ssh://{scp_remote.group(1)}"
    return "configured remote (redacted)"

command_fingerprint = hashlib.sha256(command.encode("utf-8")).hexdigest()
log_summary = (
    f"Acceptance command status: {command_status} (exit {exit_code}). "
    "Standard output and standard error were discarded.\n"
)
Path(log_file).write_text(log_summary, encoding="utf-8")

body = f"""### AI RUN EVIDENCE
- Model/tooling context (high level, no secrets):
  - Assistant/tool: native shell acceptance runner (`ci/run_task_acceptance_check.sh`)
  - Execution mode: {execution_mode} invocation
  - Key constraints/rules consulted: task mandate acceptance command (pre-selected)
- Task outcome: NOT ASSESSED
- Acceptance criteria: not evaluated by this runner; map agreed criteria to separate evidence
- Tested state:
  - Repository remote (sanitized): {safe_remote(remote)}
  - Exact commit: {commit}
  - Uncommitted source identity: {dirty_id}
  - Additional acceptance input identity: {input_id}
  - Runtime environment: {runtime_environment}
- Checks run:
  - Command source: {command_source}
  - Command fingerprint (SHA-256): {command_fingerprint}
  - Acceptance command status: {command_status}
  - Result: exit {exit_code}
- Artifacts/logs:
  - Local log: execution status only; command text and output are not retained
- Assumptions:
  - Command selection and sufficiency are not authenticated by this runner
- Known limitations:
  - A passing command does not establish that the task's acceptance criteria are met
  - The command fingerprint does not authenticate the command or its inputs
- Unverified or stale checks, and why:
  - Evidence is historical if the source tree or declared inputs change after this run
- Merge/deployment authorization (separate from verification):
  - Not recorded here
"""
Path(evidence_path).write_text(body, encoding="utf-8")
next_step = (
    "Check each original criterion and continue any remaining authorized work."
    if command_status == "PASS"
    else "Diagnose the failed check and reverify within the repair budget."
)
print(
    f"Acceptance command status: {command_status} (exit {exit_code}). "
    f"Task outcome: NOT ASSESSED. {next_step}",
    file=sys.stderr,
)
PY

exit "$EXIT"
