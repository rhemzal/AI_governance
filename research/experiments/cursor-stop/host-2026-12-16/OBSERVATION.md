# Native Stop / completion observation — 2026-12-16

_Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance)._

Authorized after merge of [PR #96](https://github.com/rhemzal/AI_governance/pull/96)
(`d0b4157` on `main`). Operator also authorized a live IDE trial for AEP-013.
Harbor and a hand-run of `kit-verify-stop.sh` are not native IDE Stop evidence.

## Merge

| Piece | Value |
| --- | --- |
| Implementation PR | [#96](https://github.com/rhemzal/AI_governance/pull/96) merged 2026-12-16T07:34:22Z |
| Plan PR | [#95](https://github.com/rhemzal/AI_governance/pull/95) merged 2026-12-16T07:34:23Z |
| Merge commit | `d0b4157` |

## Disposable trial fixture

Private path: `jobs/013-ide-trial-4P1NGt0i` (gitignored). Policy gate `assigned-plans`
runs `check_completion.py`. Recorder marker armed under that tree for Agent CLI
attempts.

### Shell adapter (not native IDE)

| Step | Result |
| --- | --- |
| Preflight Stop (`loop_count` 0) with broken `beta.md` | `followup_message` names `beta.md` and the budget repair; does not ask to edit `held.md` (`trial-preflight-followup.json`) |
| Same path after live repair | `{}` allow (`trial-post-repair-stop.json`) |

### Live Composer Agent CLI (authorized)

| Piece | Value |
| --- | --- |
| Agent build | `2026.12.10-878bda3` |
| Model | `composer-2.5` |
| Auth | `CURSOR_API_KEY` from host harbor.env (CLI reported "Not logged in" but accepted the key) |
| Outcome | Repaired `beta.md` only; `check_completion.py` → `complete` exit 0; `held.md` unchanged |
| Stop dispatch | **No** `.cursor/hooks/stop-invocations.jsonl` row from the Agent CLI session |

This matches the opt-in guidance: Agent CLI / `--print` does **not** establish
native Cursor IDE Stop dispatch. File grades and the shell adapter still show the
completion checker works end-to-end on a live model repair.

## Native Cursor IDE Stop

| Piece | Value |
| --- | --- |
| Open Cursor workspace (host) | `/home/risa/AI_governance` (not the implementation worktree) |
| Worktree arming | `.cursor/hooks/record-stop-invocations` on `AI_governance-012-r1-013` produced **no** JSONL — Stop did not target that tree |
| Main checkout recorder | Marker already present; live log `.cursor/hooks/stop-invocations.jsonl` |
| Kit agent boundary | `verify.sh --boundary agent` exit 0 (`verify-agent.json`) |
| Harvested native row | `2026-12-16T07:26:04Z`, source `cursor`, Cursor `3.35.4`, `loop_state` `count:0`, `decision` `allow`, `verify_rc` 0, `detail` `pass` (`main-checkout-last-stop.json`) |
| Post-arming research-session turns | No additional JSONL row after the worktree arming / merge turns — this Composer session did not append to the host log |

The harvested row proves this host still **dispatches** native Cursor Stop for the
installed kit verifier (allow path), on Cursor server **3.35.4**. It does **not**
exercise the disposable `check_completion.py` policy: that requires the disposable
trial directory to be the open Cursor workspace. Shell adapter evidence above remains
the completion-checker Stop path.

Worktree marker removed after harvest. Leave the main-checkout marker to the operator.

## Decisions

| Surface | Decision |
| --- | --- |
| Direct / shell Stop + `check_completion.py` | **Pass** (follow-up then allow; hold respected) |
| Live Composer CLI repair | **Pass** for file outcome; **no** Stop hook dispatch |
| Native Cursor IDE Stop (kit gates on host checkout) | **Pass** — allow row on Cursor 3.35.4 (`2026-12-16T07:26:04Z`) |
| Native IDE Stop with `check_completion.py` policy | **Unverified** — needs disposable trial opened as the Cursor workspace |
