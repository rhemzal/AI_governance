#!/usr/bin/env bash
# shellcheck shell=bash
# Cursor stop hook for the experimental spec-gates adapter.
#
# Host contract observed in Cursor IDE 3.27.22
# (commit b1aa50cb6db84fd3e8c808259cb172ea73425c10) and the same stop mapping
# in Cursor Agent CLI 2026.10.01-e373342:
#   stdin is JSON. The native loop counter is loop_count (starts at 0).
#   This host does not send stop_hook_active.
#   stdout must be one JSON object. {"followup_message":"..."} is the next
#   user turn. {} allows the stop.
#   Exit 2 does not continue a stop hook. The host drops the reason and
#   substitutes {}. Always exit 0 after writing the JSON object.
# The hook entry's loop_limit (default 5) skips this script once loop_count
# reaches it. Each invocation the host still runs re-checks the gate.
# stop_hook_active is honored only as a Claude-compatible loop guard.
# A missing verifier or an exit other than 0 or 2 asks once (loop_count 0)
# for an UNVERIFIED report. A later loop_count allows the stop.
# verify.sh also exits 0 at agent when another run holds .specify/gates/.lock
# ("skipped: the gate run of pid …"). That is not a green gate. Wait up to
# KIT_STOP_LOCK_WAIT_S seconds (default 140) and re-run so a concurrent Cursor
# / Claude Stop can finish evaluating. If the skip remains, treat it as
# unavailable (UNVERIFIED once) so completion / quality checks are not falsely
# allowed. Optional recorder rows may include lock_skipped and policy_sha256.
set -euo pipefail

INPUT="$(cat 2>/dev/null || true)"

emit() {
  KIND="$1" FOLLOWUP_MSG="${2:-}" python3 -c '
import json, os, sys
kind = os.environ["KIND"]
if kind == "followup":
    json.dump({"followup_message": os.environ.get("FOLLOWUP_MSG", "")}, sys.stdout)
else:
    json.dump({}, sys.stdout)
sys.stdout.write("\n")
'
}

if [[ -n "${CURSOR_PROJECT_DIR:-}" && -d "${CURSOR_PROJECT_DIR}" ]]; then
  PROJECT_ROOT="${CURSOR_PROJECT_DIR}"
else
  PROJECT_ROOT="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
fi

loop_state="$(printf '%s' "$INPUT" | python3 -c '
import json, sys
raw = sys.stdin.read()
try:
    data = json.loads(raw) if raw.strip() else {}
except Exception:
    data = {}
if not isinstance(data, dict):
    data = {}
if data.get("stop_hook_active") is True:
    print("claude-active")
else:
    try:
        count = int(data.get("loop_count") or 0)
    except Exception:
        count = 0
    print("count:%s" % count)
' 2>/dev/null || printf '%s\n' "count:0")"

policy_sha256() {
  local policy="$PROJECT_ROOT/.specify/gates/policy.json"
  [[ -f "$policy" ]] || { printf ''; return 0; }
  python3 -c 'import hashlib, pathlib, sys; p=pathlib.Path(sys.argv[1]); print(hashlib.sha256(p.read_bytes()).hexdigest())' \
    "$policy" 2>/dev/null || printf ''
}

record() {
  local decision="$1" verify_rc="$2" detail="$3"
  local marker="$PROJECT_ROOT/.cursor/hooks/record-stop-invocations"
  [[ -f "$marker" ]] || return 0
  DECISION="$decision" VERIFY_RC="$verify_rc" DETAIL="$detail" \
    LOOP_STATE="$loop_state" CURSOR_VERSION="${CURSOR_VERSION:-}" \
    PROJECT_ROOT="$PROJECT_ROOT" LOCK_SKIPPED="${LOCK_SKIPPED:-0}" \
    POLICY_SHA256="$(policy_sha256)" python3 -c '
import json, os
from datetime import datetime, timezone
path = os.path.join(os.environ["PROJECT_ROOT"], ".cursor", "hooks", "stop-invocations.jsonl")
row = {
    "ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "source": "cursor",
    "cursor_version": os.environ.get("CURSOR_VERSION") or None,
    "loop_state": os.environ.get("LOOP_STATE"),
    "decision": os.environ.get("DECISION"),
    "verify_rc": int(os.environ.get("VERIFY_RC") or "0"),
    "detail": os.environ.get("DETAIL") or "",
    "lock_skipped": os.environ.get("LOCK_SKIPPED") == "1",
    "policy_sha256": os.environ.get("POLICY_SHA256") or None,
}
with open(path, "a", encoding="utf-8") as fh:
    fh.write(json.dumps(row, ensure_ascii=True) + "\n")
' || true
}

finish() {
  record "$1" "$2" "$3"
  if [[ "$1" == "followup" ]]; then
    emit followup "$4"
  else
    emit allow
  fi
  exit 0
}

loop_count=0
case "$loop_state" in
  count:*) loop_count="${loop_state#count:}" ;;
esac

if [[ "$loop_state" == "claude-active" ]]; then
  printf '%s\n' "gates: stop_hook_active set; allowing stop." >&2
  finish allow 0 "claude-loop-guard" ""
fi

# The host may stop when the gate cannot run. Say so once, on loop_count 0,
# so the agent is asked to report UNVERIFIED. A later count allows the stop
# and does not spend the host's follow-up cap on the same notice.
ask_unverified() {
  local why="$1" verify_rc="$2" detail="$3"
  local msg
  msg="Quality gate did not run (${why}). Report this work as UNVERIFIED. Do not claim it is verified, and do not change the gate so this stop can succeed."
  if [[ "$loop_count" != "0" ]]; then
    printf 'gates: %s; allowing stop after the unverified notice.\n' "$why" >&2
    finish allow "$verify_rc" "$detail" ""
  fi
  printf 'gates: %s; asking for an unverified report.\n' "$why" >&2
  finish followup "$verify_rc" "$detail" "$msg"
}

VERIFY="$PROJECT_ROOT/.specify/gates/verify.sh"
if [[ ! -x "$VERIFY" ]]; then
  ask_unverified "verify.sh missing" 0 "missing-verify"
fi

run_agent_verify() {
  set +e
  OUTPUT="$(
    cd "$PROJECT_ROOT"
    unset CLAUDE_PROJECT_DIR CURSOR_PROJECT_DIR
    "$VERIFY" --boundary agent 2>&1
  )"
  RC=$?
  set -e
}

lock_skipped_output() {
  printf '%s' "$OUTPUT" | grep -q 'skipped: the gate run of pid'
}

run_agent_verify

# A concurrent Stop in the same tree can make verify.sh skip. Wait for the
# holder and evaluate for real; a remaining skip is still not a pass.
wait_s="${KIT_STOP_LOCK_WAIT_S:-140}"
if [[ ! "$wait_s" =~ ^[0-9]+$ ]]; then
  wait_s=140
fi
waited=0
while [[ "$RC" == "0" ]] && lock_skipped_output && [[ "$waited" -lt "$wait_s" ]]; do
  sleep 1
  waited=$((waited + 1))
  run_agent_verify
done

LOCK_SKIPPED=0
if [[ "$RC" == "0" ]] && lock_skipped_output; then
  LOCK_SKIPPED=1
fi

case "$RC" in
  0)
    if [[ "$LOCK_SKIPPED" == "1" ]]; then
      printf 'gates: agent gate lock held; deferred gates were not evaluated.\n%s\n' "$OUTPUT" >&2
      ask_unverified "agent gate lock held (deferred)" 0 "lock-skipped"
    fi
    finish allow 0 "pass" ""
    ;;
  2)
    MSG="$(printf '%s\n\nQuality gate failed at the agent boundary. Fix the issues above before stopping.' "$OUTPUT")"
    MSG="$(printf '%s' "$MSG" | python3 -c 'import sys; t=sys.stdin.read(); sys.stdout.write(t[-6000:] if len(t)>6000 else t)')"
    finish followup 2 "gate-failed" "$MSG"
    ;;
  *)
    printf 'gates: verify.sh could not run (exit %s).\n%s\n' "$RC" "$OUTPUT" >&2
    ask_unverified "verifier exit ${RC}" "$RC" "unavailable"
    ;;
esac
