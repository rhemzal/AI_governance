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
| Worktree recorder | `.cursor/hooks/record-stop-invocations` armed on the implementation worktree |
| Kit agent boundary before arming | `verify.sh --boundary agent` exit 0 (`verify-agent.json`) |
| Expected stimulus | End of the Cursor IDE agent turn that armed the recorder |
| Result at write time | **Pending harvest** — no `stop-invocations.jsonl` yet in the worktree |

Append the harvested JSONL row and Cursor server version here once the IDE Stop
fires. Remove the marker after copying the row. Do not treat a direct script call
as that row.

## Decisions

| Surface | Decision |
| --- | --- |
| Direct / shell Stop + `check_completion.py` | **Pass** (follow-up then allow; hold respected) |
| Live Composer CLI repair | **Pass** for file outcome; **no** Stop hook dispatch |
| Native Cursor IDE Stop dispatch | **Pending** (recorder armed; harvest after IDE end-of-turn) |
