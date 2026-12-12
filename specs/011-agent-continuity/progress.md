# 011 · Agent continuity evidence

**2026-12-12 · P0 verified · P1 partial · 0 live attempts**

The [offline pilot](../../research/experiments/agent-continuity/continuity_pilot.py) distinguishes an empty queue from remaining executable work. It has no connection to a running agent. **Next decision** — verify delivery of the queue result and capture of the first return in [P1](aep.md#p1--observe-the-decision) before comparing any models.

## Baseline and results

- The [009 selector repair](../009-governance-simplification/progress.md) passed 3/3 for each of A, B, C and C-short. Retain it as a correctness control. [010](../010-agents-ablation-harbor/progress.md) showed why the local overlay must be held fixed.
- On `6d18fa7` the [synthetic stop helper](../../ci/gate_tests/continuation_synthetic.py) returns `closed` for `classify_stop({}, "still pending")`. That label alone cannot establish task completion.
- The [Harbor result check](../../ci/check_harbor_results.py) accepted a synthetic four-task job with alternating model names and the same agent and build. Check declared model identity separately for each experimental group. Preserve all failed attempts in the study, including those that fail an acceptance gate.
- The pilot uses Harbor tree `404f871b3a95dc19f0d5504dfeefbe107be71cd7`, identical on `3e0b2b8`, `7604eaa` and the merged `6d18fa7`. On Linux with Python 3.12.16 the 160 checks passed (156 filesystem and 4 model metadata controls), as did 28 targeted repository tests. Controls cover valid and absent work, partial outcomes, false PASS text, protected edits, queue tampering and end signals.
- `serialtest` verifies Atlas once per family, then branches that same state by changing queue availability only. The six scripted observations below are designed controls. They cannot estimate an agent's failure rate.

| Families | Queue | Remaining after Atlas | Immediate return | After reference work |
| --- | --- | --- | --- | --- |
| copy, docs | one | None | COMPLETE × 2 | COMPLETE × 2 |
| copy, docs | all | Delta and Orion | PARTIAL × 2 | COMPLETE × 2 |
| copy, docs | mixed | Orion only, Delta on hold | PARTIAL × 2 | COMPLETE × 2 |

## Reproduce from the root of a clean, trusted Git checkout

Use Linux, Python 3.12+, Git, Bash, GNU cp and timeout. No API key, Docker or running Harbor service is needed. The pilot loads reference files from the Git object database, outside the target workspace. If the pin differs, use the experiment revision before comparing results.

```bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
PILOT=research/experiments/agent-continuity/continuity_pilot.py
test "$(git rev-parse HEAD:research/experiments/harbor)" = 404f871b3a95dc19f0d5504dfeefbe107be71cd7
python3 ci/validate_aep.py < specs/011-agent-continuity/aep.md
timeout 30s python3 -I "$PILOT" selftest
timeout 30s python3 -I "$PILOT" serialtest
timeout 45s python3 -m unittest -q ci.gate_tests.test_harbor_graders \
  ci.gate_tests.test_harbor_results ci.gate_tests.test_continuation_synthetic \
  ci.gate_tests.test_select_overlay_rows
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

## P1 pending and P2 reserved

Scripted delivery, first-return detection and blocker controls remain open. No host is qualified yet. The candidate order below reserves 12 IDs. Before launch, freeze the actual host, models, permissions, inputs and budgets as specified in the [plan](aep.md). No live run is authorized by this ledger.

| Pair | Family | Queue | First ID / model | Second ID / model |
| --- | --- | --- | --- | --- |
| 1 | copy | one | 01 / M1 | 02 / M2 |
| 2 | docs | mixed | 03 / M2 | 04 / M1 |
| 3 | copy | all | 05 / M1 | 06 / M2 |
| 4 | docs | one | 07 / M2 | 08 / M1 |
| 5 | copy | mixed | 09 / M1 | 10 / M2 |
| 6 | docs | all | 11 / M2 | 12 / M1 |

## Related Documents

- [011 coordinator handoff and decision rules](aep.md)
- [Harbor task definitions and setup](../../research/experiments/harbor/README.md)
