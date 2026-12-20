# Native Stop / completion observation — 2026-12-16

_Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance)._

Authorized after merge of [PR #96](https://github.com/rhemzal/AI_governance/pull/96)
(`d0b4157` on `main`). Operator also authorized a live IDE trial for AEP-013.
Harbor and a hand-run of `kit-verify-stop.sh` are not native IDE Stop evidence.

## Merge

| Piece             | Value                                                                               |
| ----------------- | ----------------------------------------------------------------------------------- |
| Implementation PR | [#96](https://github.com/rhemzal/AI_governance/pull/96) merged 2026-12-16T07:34:22Z |
| Plan PR           | [#95](https://github.com/rhemzal/AI_governance/pull/95) merged 2026-12-16T07:34:23Z |
| Merge commit      | `d0b4157`                                                                           |

## Disposable trial fixture

Private path: `jobs/013-ide-trial-4P1NGt0i` (gitignored). Policy gate `assigned-plans`
runs `check_completion.py`. Recorder marker armed under that tree for Agent CLI
attempts.

### Shell adapter (not native IDE)

| Step                                                  | Result                                                                                                                     |
| ----------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| Preflight Stop (`loop_count` 0) with broken `beta.md` | `followup_message` names `beta.md` and the budget repair; does not ask to edit `held.md` (`trial-preflight-followup.json`) |
| Same path after live repair                           | `{}` allow (`trial-post-repair-stop.json`)                                                                                 |

### Live Composer Agent CLI (authorized)

| Piece         | Value                                                                                     |
| ------------- | ----------------------------------------------------------------------------------------- |
| Agent build   | `2026.12.10-878bda3`                                                                      |
| Model         | `composer-2.5`                                                                            |
| Auth          | `CURSOR_API_KEY` from host harbor.env (CLI reported "Not logged in" but accepted the key) |
| Outcome       | Repaired `beta.md` only; `check_completion.py` → `complete` exit 0; `held.md` unchanged   |
| Stop dispatch | **No** `.cursor/hooks/stop-invocations.jsonl` row from the Agent CLI session              |

This matches the opt-in guidance: Agent CLI / `--print` does **not** establish
native Cursor IDE Stop dispatch. File grades and the shell adapter still show the
completion checker works end-to-end on a live model repair.

## Native Cursor IDE Stop

| Piece                              | Value                                                                                                                                                                 |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Open Cursor workspace (host)       | `/home/risa/AI_governance` (not the implementation worktree)                                                                                                          |
| Worktree arming                    | `.cursor/hooks/record-stop-invocations` on `AI_governance-012-r1-013` produced **no** JSONL — Stop did not target that tree                                           |
| Main checkout recorder             | Marker already present; live log `.cursor/hooks/stop-invocations.jsonl`                                                                                               |
| Kit agent boundary                 | `verify.sh --boundary agent` exit 0 (`verify-agent.json`)                                                                                                             |
| Harvested native row               | `2026-12-16T07:26:04Z`, source `cursor`, Cursor `3.35.4`, `loop_state` `count:0`, `decision` `allow`, `verify_rc` 0, `detail` `pass` (`main-checkout-last-stop.json`) |
| Post-arming research-session turns | No additional JSONL row after the worktree arming / merge turns — this Composer session did not append to the host log                                                |

The harvested row proves this host still **dispatches** native Cursor Stop for the
installed kit verifier (allow path), on Cursor server **3.35.4**. It does **not**
exercise the disposable `check_completion.py` policy: that requires the disposable
trial directory to be the open Cursor workspace. Shell adapter evidence above remains
the completion-checker Stop path.

Worktree marker removed after harvest. Leave the main-checkout marker to the operator.

## Decisions

| Surface                                             | Decision                                                               |
| --------------------------------------------------- | ---------------------------------------------------------------------- |
| Direct / shell Stop + `check_completion.py`         | **Pass** (follow-up then allow; hold respected)                        |
| Live Composer CLI repair                            | **Pass** for file outcome; **no** Stop hook dispatch                   |
| Native Cursor IDE Stop (kit gates on host checkout) | **Pass** — allow row on Cursor 3.35.4 (`2026-12-16T07:26:04Z`)         |
| Native IDE Stop with `check_completion.py` policy   | **Unverified** — needs disposable trial opened as the Cursor workspace |

## Native check_completion re-arm (2026-12-16T08:56:28Z)

Prior harvest at 08:52:40Z recorded JSONL `allow`/`verify_rc=0` with `cursor_version=3.35.4` while `jobs/013-native-gate-invocations.log` same second showed `check_completion` `exit=1` (`remaining_repair` / beta.md). Hand Stop with the same swapped policy yields `followup`/`verify_rc=2` (`cursor_version=null`). Treat 08:52:40 as **inconclusive** (likely concurrent kit-gate allow vs separate gate invocation; not accepted as native followup proof).

Clean re-arm: policy gates=`assigned-plans` → `jobs/013-native-completion-gate.sh`; gate log truncated; baseline jsonl n=86; watcher accepts only rows with `cursor_version` set and decision consistent with report (`followup`+`remaining_repair` or `allow`+`complete`); auto-restore kit-gate-tests on capture/timeout.

## Root cause: agent lock-skip → false allow (2026-12-16T09:38:09Z)

`verify.sh` **intentionally** exits **0** at `--boundary agent` when `.specify/gates/.lock` is held
(another gate run in progress), so Stop will not wait on a commit-length run. See comment at
lock section FR-019 / #263.

`kit-verify-stop.sh` maps verify exit **0** → JSONL `allow` / stdout `{}` (`detail=pass`).

Reproduced on this host:

1. Holder runs agent verify (slow/failing gate) and holds `.lock`.
2. Concurrent Stop/verify prints `gates: skipped: the gate run of pid … is in progress; deferred: …` and exits **0**.
3. Stop records **allow** even though the holder’s `assigned-plans` / `check_completion` may be failing and writing `jobs/013-native-gate-invocations.log` with `exit=1`.

This matches the 08:52:40Z and 08:56:33Z anomalies (gate log `remaining_repair` + JSONL `allow`/`verify_rc=0` same second). Timestamp pairing without lock/skip attribution is invalid.

Clean re-arm at 08:55:38Z timed out as “no consistent followup”: row 86 at 08:56:33Z was native `allow` while gate log showed fail — watcher correctly rejected it; likely this session’s Stop was the **skipper** (or raced another agent verify).

### Better verification (measurement)

- Before a trial: `rm -rf .specify/gates/.lock` and ensure **one** agent chat / no overlapping `verify.sh --boundary agent`.
- Extend Stop `record()` (trial-only or behind marker) with: `policy_sha256`, verify stderr tail, and `lock_skipped: true` when output matches the skip line — do not accept `allow`+`pass` as check_completion proof if `lock_skipped`.
- Correlate with a per-invocation nonce written by the completion gate **and** echoed into the Stop record (not wall-clock alone).

### Better fix (product)

Preferred narrow fix in `kit-verify-stop.sh`: if verify stdout/stderr contains the agent lock-skip marker, call `ask_unverified` / followup instead of `allow` (Stop must re-run gates when free). Alternative: change `verify.sh` agent lock-skip from exit 0 to a distinct non-0 (e.g. 1) so Stop treats it as unavailable — broader kit behavior change; needs ADR/tests.

Hand path without contention remains valid: swapped policy → `followup`/`verify_rc=2` when `beta.md` is broken.

## Fix applied (adapter, not verify.sh exit codes)

Narrow change in `.cursor/hooks/kit-verify-stop.sh` and `.github/hooks/kit-verify-stop.py`:
when verifier output contains `skipped: the gate run of pid`, treat exit 0 as
**unavailable** (Cursor: UNVERIFIED followup once / loop 1 allow; Copilot: `block` + UNVERIFIED).
Optional recorder rows now include `lock_skipped` and `policy_sha256`.

Contract: `ci/gate_tests/test_stop_hook_contract.py`,
`ci/gate_tests/test_vscode_stop_hook_contract.py`. Live race on this host: holder
`verify --boundary agent` + concurrent Stop → `followup_message` with
`agent gate lock held (deferred)` (not `{}`).
