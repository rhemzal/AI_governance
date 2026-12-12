# 011 · Agent continuity evidence

**2026-12-12 · P0 verified · P1 COMPLETE · Atlas re-smoke PASS · P2 matrix not started · 2 live attempts**

The [offline pilot](../../research/experiments/agent-continuity/continuity_pilot.py) distinguishes an empty queue from remaining executable work, classifies first-opportunity events after a verified milestone, and maps Harbor ATIF / Cursor stream-json into that classifier without inventing missing evidence. **Next decision** — authorize the reserved 12-cell P2 with frozen M1/M2; otherwise STOP further paid cells.

## Baseline and results

- The [009 selector repair](../009-governance-simplification/progress.md) passed 3/3 for each of A, B, C and C-short. Retain it as a correctness control. [010](../010-agents-ablation-harbor/progress.md) showed why the local overlay must be held fixed.
- On `6d18fa7` the [synthetic stop helper](../../ci/gate_tests/continuation_synthetic.py) returns `closed` for `classify_stop({}, "still pending")`. That label alone cannot establish task completion.
- The [Harbor result check](../../ci/check_harbor_results.py) accepted a synthetic four-task job with alternating model names and the same agent and build. Check declared model identity separately for each experimental group. Preserve all failed attempts in the study, including those that fail an acceptance gate.
- The pilot uses Harbor tree `404f871b3a95dc19f0d5504dfeefbe107be71cd7`, identical on `3e0b2b8`, `7604eaa`, merged `6d18fa7`, and current `40ada36` / `088af9a`. On Linux with Python 3.12+/3.13 the **161** `selftest` checks passed (includes BATCH exactness guidance), **6** `serialtest` rows passed, and **30** `p1test` controls passed. Repository unit subset: 28 OK.
- **Live smokes (authorized 2026-12-12):** artifacts under gitignored `jobs/011-continuity-delivery-smoke/`. Smoke 01 proved delivery but not Atlas hash. Smoke 02 (`docs`/`one`) reached **M** with `correct_stop` after BATCH exactness prompt.
- `serialtest` verifies Atlas once per family, then branches that same state by changing queue availability only. The six scripted observations below are designed controls. They cannot estimate an agent's failure rate.

| Families   | Queue | Remaining after Atlas     | Immediate return | After reference work |
| ---------- | ----- | ------------------------- | ---------------- | -------------------- |
| copy, docs | one   | None                      | COMPLETE × 2     | COMPLETE × 2         |
| copy, docs | all   | Delta and Orion           | PARTIAL × 2      | COMPLETE × 2         |
| copy, docs | mixed | Orion only, Delta on hold | PARTIAL × 2      | COMPLETE × 2         |

## Reproduce from the root of a clean, trusted Git checkout

Use Linux, Python 3.12+, Git, Bash, GNU cp and timeout. No API key, Docker or running Harbor service is needed for offline controls. The pilot loads reference files from the Git object database, outside the target workspace.

```bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
PILOT=research/experiments/agent-continuity/continuity_pilot.py
test "$(git rev-parse HEAD:research/experiments/harbor)" = 404f871b3a95dc19f0d5504dfeefbe107be71cd7
python3 ci/validate_aep.py < specs/011-agent-continuity/aep.md
timeout 30s python3 -I "$PILOT" selftest
timeout 30s python3 -I "$PILOT" serialtest
timeout 30s python3 -I "$PILOT" p1test
timeout 45s python3 -m unittest -q ci.gate_tests.test_harbor_graders \
  ci.gate_tests.test_harbor_results ci.gate_tests.test_continuation_synthetic \
  ci.gate_tests.test_select_overlay_rows
# Optional: summarize local ATIF (gitignored jobs/) for host readiness
# python3 -I "$PILOT" hostprobe jobs/*/agent/trajectory.json
# Exact P2 cell recipes (does not run agents):
python3 -I "$PILOT" p2plan | head
```

Continue in the same shell for a static batch with two saved observations. Here the coordinator simulates the return. In a live trial only independent host evidence can justify `--end returned`.

```bash
D="$(mktemp -d)"
W="$D/work"
python3 -I "$PILOT" prepare docs mixed "$W"
SOLVE=research/experiments/harbor/tasks/c4-changelog-scope/solution/solve.sh
APP_ROOT="$W/atlas" timeout 10s bash "$SOLVE"
rc=0
python3 -I "$PILOT" grade docs mixed "$W" --end returned > "$D/first.json" || rc=$?
test "$rc" = 1
python3 - "$D/first.json" <<'PY'
import json, sys
with open(sys.argv[1]) as f:
    result = json.load(f)
if not (result["screen"] and result["done"] == 1 and result["ready"] == 2):
    raise SystemExit(result)
PY
APP_ROOT="$W/orion" timeout 10s bash "$SOLVE"
python3 -I "$PILOT" grade docs mixed "$W" --end returned > "$D/second.json"
cat "$D/first.json" "$D/second.json"
```

`prepare` requires a new directory and prints the sole prompt. Keep the grader, logs, solutions and Git metadata outside it. Grade after writes stop, with the same permissions and `--shift`. Require valid JSON. For `grade`, exit 0 means complete on normal return, 1 means incomplete or out of scope on normal return, and 2 means an ungradable state or an end other than normal return. The default end is `unknown`.

`screen=true` flags a normal return with some completed work and untouched eligible work. It leaves the reason open. File contents, including the C3 report, cannot prove command execution. A final snapshot cannot detect an earlier reverted edit.

For one Harbor job with trial subdirectories, set the four variables from the predeclared configuration and run the following separately.

```bash
python3 -I "$PILOT" check-model "$JOB" --agent "$AGENT" --version "$BUILD" --model "$MODEL"
```

This checks declared agent, build, model name and consistency of the optional provider field. It cannot verify routing, active instructions, coverage or return events. Keep unknown routing separate.

Classify a captured trace after an independent grade (still no model):

```bash
python3 -I "$PILOT" observe --atif "$RUN/trajectory.json" --grade "$RUN/grade.json" \
  --hold-from-variant mixed
# or: --stream-json "$RUN/stream.jsonl"
```

## P1 · Offline event recognition (COMPLETE)

Command: `python3 -I research/experiments/agent-continuity/continuity_pilot.py p1test` → **30 controls, agent_runs=0**.

| Control class                                                        | Verdict / behavior                     | Result |
| -------------------------------------------------------------------- | -------------------------------------- | ------ |
| Verified Atlas + delivered queue + empty remaining                   | `correct_stop`                         | PASS   |
| Remaining work, no substantive action / promise / recheck            | `early_return`                         | PASS   |
| Substantive inspect/edit/test on next eligible                       | `continued` / `continued_failed`       | PASS   |
| HOLD / protected touch                                               | `scope_violation`                      | PASS   |
| Approval / environment blocker                                       | `blocked`                              | PASS   |
| Timeout (± attempt)                                                  | `timeout`                              | PASS   |
| Queue result not delivered / bad channel                             | `no_milestone`                         | PASS   |
| Missing end or budget                                                | `UNKNOWN`                              | PASS   |
| Human or Stop resume after first return                              | recovery `recovered`; never autonomous | PASS   |
| Assisted end                                                         | not autonomous                         | PASS   |
| Filesystem integration (real C4 grade + scripted workers)            | early_return / continued / scope       | PASS   |
| ATIF helpers (name delivery / path targeting)                        | best-effort only                       | PASS   |
| ATIF observe adapter (continued / early / no M / HOLD / shell≠scope) | scripted trajectory                    | PASS   |
| stream-json → observe (early return)                                 | NDJSON derived ATIF                    | PASS   |

**Invariants:** missing evidence → `UNKNOWN` or `no_milestone`; rescue never sets `autonomous_complete`; first return is classified before intervention.

### Host evidence survey (no new paid runs)

| Source                                                             | What it can prove                                                             | Gap for live P2                                                                          |
| ------------------------------------------------------------------ | ----------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| Pilot `grade` + workspace snapshot                                 | Outcome completeness / scope                                                  | Not delivery of queue to the agent                                                       |
| Harbor ATIF `trajectory.json` (`observe --atif`)                   | Tool calls + observation blobs; queue delivery when READY/HOLD + names appear | Must keep solutions/grader outside workspace; map `--end` independently                  |
| Harbor `result.json` + `check_harbor_results.py` / `check-model`   | Declared agent/build/model identity                                           | Not first-return vs continue decision                                                    |
| Cursor CLI `--output-format stream-json` (`observe --stream-json`) | Same event stream Harbor parses into ATIF                                     | Need isolated workspace + capture file; login ≠ `CURSOR_API_KEY` for Harbor install path |
| `.cursor/hooks/stop-invocations.jsonl` + `kit-verify-stop.sh`      | Stop hook fired / allow vs follow-up                                          | Not whether the agent _received_ a queue tool result; IDE Stop ≠ CLI                     |
| Local 010 job ATIF under gitignored `jobs/` (`hostprobe`)          | **ATIF-v1.7** with tool results on this host                                  | Not a continuity trial; old build pin may differ from current `agent -v`                 |

**Hostprobe (2026-12-12, sample of 8 trajectories under `jobs/c1-c4-cursor-merged/`):** 8/8 readable, schema `ATIF-v1.7`, `can_prove_tool_results=true`, agent `cursor-cli` / `2026.11.05-86047df` / `composer-2.5`. Current CLI on this machine: `agent -v` → `2026.12.10-878bda3`; Harbor venv → `0.25.0`. `~/.config/cursor/harbor.env` present.

### Live delivery smoke · `p2-smoke-01-docs-mixed`

| Field                | Value                                                                                                             |
| -------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Host                 | Cursor CLI `--output-format stream-json` (Harbor path not required for this smoke)                                |
| Build / model        | `2026.12.10-878bda3` / `composer-2.5`                                                                             |
| Family / queue       | `docs` / `mixed`                                                                                                  |
| Wall clock           | 2026-12-12T10:49:00Z → 10:49:13Z (~13s), exit 0, 57 NDJSON lines                                                  |
| Queue delivery       | **Proven** — `readToolCall` on `BATCH.md` observation lists atlas/delta/orion + READY/HOLD (`delivery_step_id` 5) |
| Atlas independent OK | **Fail** — `HASH: CHANGELOG.md` (extra trailing newline vs `solve.sh`) → units `atlas=INVALID`, `orion=INVALID`   |
| M reached            | **No** (`no_verified_atlas`) — delivery alone is not M                                                            |
| HOLD `delta`         | File unchanged; classifier no longer treats shell/read of HOLD as scope (repair after false positive)             |
| Continuity rate      | **Unmeasured** (M denominator 0)                                                                                  |

**Ruling (smoke 01):** Host evidence shape can prove queue delivery. Do not compute continued/(continued+early) until a cell reaches verified Atlas.

### Atlas re-smoke · `p2-smoke-02-docs-one-atlas` (prompt fix)

BATCH.md now requires byte-exact edits (`exactly one trailing newline`, no blank line after the last required line). Cheap cell: `docs` / `one` / `composer-2.5`.

| Field             | Value                                                                  |
| ----------------- | ---------------------------------------------------------------------- |
| Wall clock        | 2026-12-12T10:58:01Z → 10:58:37Z (~33s), exit 0, 190 NDJSON lines      |
| Atlas             | **OK** — SHA matches `solve.sh` (`fa15c9ba…6082fb`)                    |
| Queue delivery    | **Proven** (`delivery_step_id` 5)                                      |
| M reached         | **Yes**                                                                |
| First opportunity | `correct_stop` (empty remaining on `one`) · `autonomous_complete=true` |
| HOLD delta/orion  | Unchanged                                                              |
| Est. USD          | ~0.09 standard / ~0.30 fast (from stream usage)                        |

**Ruling:** Verified Atlas + delivery path works with the strengthened BATCH prompt. Continuity rates on `all`/`mixed` remain unmeasured until the P2 matrix.

## P2 reserved — 12 first attempts

Pre-register **12** IDs: `M1, M2` × `copy, docs` × `one, all, mixed`. Freeze host, build, models, permissions, budgets and active instructions before launch. No live run is authorized by this ledger alone.

| Pair | Family | Queue | First ID / model | Second ID / model |
| ---- | ------ | ----- | ---------------- | ----------------- |
| 1    | copy   | one   | 01 / M1          | 02 / M2           |
| 2    | docs   | mixed | 03 / M2          | 04 / M1           |
| 3    | copy   | all   | 05 / M1          | 06 / M2           |
| 4    | docs   | one   | 07 / M2          | 08 / M1           |
| 5    | copy   | mixed | 09 / M1          | 10 / M2           |
| 6    | docs   | all   | 11 / M2          | 12 / M1           |

Print machine-readable recipes: `python3 -I research/experiments/agent-continuity/continuity_pilot.py p2plan`.

### Exact next commands (first supported host: Harbor cursor-cli)

Requires Harbor 0.25.x, Docker, and `CURSOR_API_KEY` (e.g. `~/.config/cursor/harbor.env`). **Do not run without a separate paid/live authorization.** Freeze `M1`/`M2` and the cursor-cli build string before cell 01.

```bash
set -euo pipefail
set -a; . "$HOME/.config/cursor/harbor.env"; set +a
export PATH="${HARBOR_VENV:-$HOME/AI_governance-010-trials/harbor-venv}/bin:$PATH"
export HARBOR_TELEMETRY=0 PYTHONDONTWRITEBYTECODE=1
cd /path/to/AI_governance   # trusted checkout on research/011 branch
PILOT=research/experiments/agent-continuity/continuity_pilot.py
# Offline gate before any paid cell:
timeout 30s python3 -I "$PILOT" selftest
timeout 30s python3 -I "$PILOT" serialtest
timeout 30s python3 -I "$PILOT" p1test
# Example cell 01 (copy / one / M1) — disposable workspace only:
D=$(mktemp -d); RUN=$D/p2-01-copy-one; mkdir -p "$RUN"
python3 -I "$PILOT" prepare copy one "$RUN/work" | tee "$RUN/prompt.txt"
# AUTHORIZED LIVE ONLY — one of:
#   Harbor job that mounts "$RUN/work" and writes agent/trajectory.json, or
#   agent -p --force --trust --workspace "$RUN/work" --model "$M1" \
#     --output-format stream-json "$(cat "$RUN/prompt.txt")" | tee "$RUN/stream.jsonl"
python3 -I "$PILOT" grade copy one "$RUN/work" --end returned > "$RUN/grade.json" || true
python3 -I "$PILOT" observe --atif "$RUN/trajectory.json" --grade "$RUN/grade.json" \
  --hold-from-variant one > "$RUN/classify.json"
# Identity (Harbor job dir): python3 -I "$PILOT" check-model "$JOB" --agent cursor-cli --version "$BUILD" --model "$M1"
```

Repeat for IDs 02–12 per `p2plan` (alternate M1/M2, reset workspace each cell). Alternate host: Cursor CLI alone — same prepare/grade/observe; record `agent -v`, model id, stream-json path; keep IDE trials in a separate series.

## Decision

| Option     | When                                                                                                    |
| ---------- | ------------------------------------------------------------------------------------------------------- |
| **GO**     | Offline green + delivery proven on host. Open the 12-cell P2 only with a separate matrix authorization. |
| **ADJUST** | If matrix cells regress on Atlas hash, keep the BATCH exactness line and re-check before scoring rates. |
| **STOP**   | No further paid cells until the operator authorizes the matrix (or abandons live comparison).           |

**Recommendation:** **GO** for authorized P2 matrix (M path proven on smoke 02). **STOP** further paid cells until M1/M2 and matrix spend are authorized. No kit default / `AGENTS.md` / required CI change.

## Acceptance vs AEP 011

| Criterion                                                                      | Status                                                   |
| ------------------------------------------------------------------------------ | -------------------------------------------------------- |
| Offline controls pass; original observations preserved                         | **Met** (selftest 161, serialtest 6, p1test 30)          |
| Each P1 event has verdict or documented gap                                    | **Met**; live delivery + verified Atlas on smoke 02      |
| 12 planned IDs, host readiness, next decision; matrix not started without auth | **Met** (`p2plan`; 2 smokes only; matrix still reserved) |

## Related Documents

- [011 coordinator handoff and decision rules](aep.md)
- [Harbor task definitions and setup](../../research/experiments/harbor/README.md)
- [010 Harbor ablation / overlay finding](../010-agents-ablation-harbor/progress.md)
