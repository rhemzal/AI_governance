# Native Cursor Stop / resume observation (H8 scaffold)

_Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance)._

Harbor **`cursor-cli`** batch runs do **not** establish:

- IDE Stop hook dispatch
- Approval UX
- Resumed-session behavior (Experiment A **B7** / benchmark **B7**)

## What to observe (Tier C)

On a capable host with projected Cursor hooks:

1. Trigger Stop during an in-flight agent task with a defined follow-up message.
2. Record whether the session resumes with reconciled state vs stale evidence.
3. Compare with [`usage/AI_ENGINEERING_METHODS.md`](../../../usage/AI_ENGINEERING_METHODS.md) resume guidance.

Do not claim Harbor trial success as proof of Stop behavior.

## Host attempt (2026-11-05)

[`host-2026-11-05/OBSERVATION.md`](https://github.com/rhemzal/AI_governance/blob/2aa2014b88e73d6de2555e2a3ec83a1efc3abcac/research/experiments/cursor-stop/host-2026-11-05/OBSERVATION.md) records one
native dispatch on Cursor 3.28.7: `decision` `allow`, verifier exit 0, loop
count 0. Agent, Git, and CI boundaries and the workflow acceptance runner
passed. The fail/follow-up path was not run. A direct call of
`kit-verify-stop.sh` is not that observation. The live recorder is not part of
the kit; copy a row into the note and remove the marker.

## Host attempt (2026-12-16)

[`host-2026-12-16/OBSERVATION.md`](https://github.com/rhemzal/AI_governance/blob/2aa2014b88e73d6de2555e2a3ec83a1efc3abcac/research/experiments/cursor-stop/host-2026-12-16/OBSERVATION.md) records the post-#96 completion-checker shell path, an authorized Composer Agent CLI repair (file outcome pass; no Stop dispatch), and a harvested native IDE Stop allow on Cursor 3.35.4 for the kit gates on the host checkout. Anomalous `allow` rows concurrent with a failing completion gate were traced to agent lock-skip (`verify.sh` exit 0 while `.specify/gates/.lock` is held); Stop adapters now map that to UNVERIFIED instead of allow. Native Stop with the disposable `check_completion.py` policy under an idle lock remains the open IDE trial.

## Related documents

- Benchmark B7: [`tooling/BENCHMARK_SCENARIOS.md`](https://github.com/rhemzal/AI_governance/blob/main/tooling/BENCHMARK_SCENARIOS.md)
- Automated scenarios limits: [`research/EXTERNAL_PROJECT_EVALUATIONS.md`](../../EXTERNAL_PROJECT_EVALUATIONS.md#automated-control-scenarios-2026-11-05)
- specs/006 H8 (out of Harbor scope)

Optional experimental adapter work may live on a separate maintainer branch; nothing here
is required for kit import.
