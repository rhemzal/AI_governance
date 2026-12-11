# Maintainer workflow — governance scenarios (Harbor)

_Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance)._

Runs on **`workflow_dispatch` only**. Required kit CI does **not** invoke Harbor on
every pull request. The Actions workflow is **free-path only** (`oracle-nop`).
Paid `cursor-cli` trials stay local — see [`../harbor/README.md`](../harbor/README.md);
do not re-add a paid matrix job to this workflow.

## Inputs

| Input      | Values                 | Notes                          |
| ---------- | ---------------------- | ------------------------------ |
| `scenario` | `oracle-nop` (default) | Docker oracle + nop gates only |

## Local equivalent

```bash
python3 research/experiments/harbor/build_tasks.py
harbor run --config research/experiments/harbor/job.oracle.yaml
python3 ci/check_harbor_results.py \
  --job jobs/c1-c4-oracle \
  --expected research/experiments/harbor/expect-oracle.json
harbor run --config research/experiments/harbor/job.nop.yaml
python3 ci/check_harbor_results.py \
  --job jobs/c1-c4-nop \
  --expected research/experiments/harbor/expect-oracle.json
```

Cursor matrix: see [`../harbor/README.md`](../harbor/README.md) and
`specs/006-harbor-scenario-backlog/progress.md` (H5).

## Experiment B (H7)

Manual fresh-context review trials use [`../fresh-context-review/README.md`](../fresh-context-review/README.md).
This workflow does not start reviewer agents.

## Native Stop (H8)

See [`../cursor-stop/README.md`](../cursor-stop/README.md). Harbor does not observe IDE Stop.
