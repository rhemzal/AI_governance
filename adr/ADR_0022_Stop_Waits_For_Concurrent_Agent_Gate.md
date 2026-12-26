# ADR 0022: Stop Waits For Concurrent Agent Gate

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it, preserve this line._

## Status

Accepted — 2026-12-20.

## Context

Cursor can run the kit Stop adapter and the projected Claude Stop hook in parallel.
Both call `verify.sh --boundary agent`. The agent boundary skips with exit 0 when
another run holds `.specify/gates/.lock`, so Stop does not wait on a commit-length
git verify. Mapping that skip to allow was a false pass. Mapping it immediately to
UNVERIFIED stopped the false pass, but then reported deferred on nearly every native
Stop in this checkout even when a lone agent verify passed.

## Decision

1. Keep `verify.sh` agent lock-skip semantics unchanged.
2. Cursor and VS Code Stop adapters wait up to `KIT_STOP_LOCK_WAIT_S` seconds
   (default 140) and re-run `verify.sh --boundary agent` after a lock-skip.
3. A skip that remains after the wait is still UNVERIFIED, not a pass.
4. Raise the Cursor Stop hook timeout to 300 seconds so wait plus a second
   evaluation can finish.

Out of scope: changing `verify.sh` lock behavior, editing the projected Claude
`verify-quality.sh`, treating a remaining skip as allow, and claiming native host
dispatch from contract tests.

## Alternatives Considered

- Keep immediate UNVERIFIED on lock-skip — rejected because concurrent Stop hooks
  then fail to evaluate a healthy gate.
- Make `verify.sh` wait at the agent boundary — rejected because that would also
  change git/CI lock interaction and the projected runtime.
- Disable one of the parallel Stop hooks — rejected because Cursor still loads both
  host routes, and adopters may rely on either adapter.

## Consequences

Stop takes longer when another agent verify is in progress, then records a real
pass or fail. Contract tests cover wait-then-evaluate and remaining-skip
UNVERIFIED. Native Cursor or VS Code dispatch still needs a fresh host session.

## Enforcement

- `.cursor/hooks/kit-verify-stop.sh`
- `.github/hooks/kit-verify-stop.py`
- `ci/gate_tests/test_stop_hook_contract.py`
- `ci/gate_tests/test_vscode_stop_hook_contract.py`

## References

- [ADR 0019](ADR_0019_VS_Code_Copilot_Stop_Adapter.md)
- [Experimental spec-gates adapter README](https://github.com/rhemzal/AI_governance/blob/main/governance/experimental/spec_gates/README.md)
