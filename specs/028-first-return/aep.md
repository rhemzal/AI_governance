# AEP-028 · What is actually delivered at the first return?

**P2 · READY for offline controls only. Live work is on HOLD.** Use the
[P1 candidate](../027-compact-guidance/aep.md#candidate-for-the-comparison).
The unit is the first handback for one assignment, before any reminder,
repair by the coordinator or second turn. A final tree can reveal missing
work. It cannot establish that the agent noticed a particular event.

## Hold the assignment constant

Prepare three fresh synthetic cases. Use the same starting files, visible
outcomes, local constraints, edit permissions, checks and budget within each
case. Withhold the answer key and test inputs, never a requested outcome.
Vary only the supplied entry in a fixed instruction slot.

| Condition | Additional instruction |
| --- | --- |
| A | Empty. Ordinary request and common project facts only. |
| B | The exact four lines frozen in 027. |
| C | The complete Tier A entry from the pinned standard snapshot in 027. |

Prepare the same read-only standard references outside automatic instruction
discovery in all conditions. Resolve C's relative links from the snapshot,
project facts from the fixture. Verify the entry hashes and a common inventory.
No other kit entry, global project rules, skills, hooks or parent checkout
may leak into the slot. C measures the effect of supplying the default entry
with references available. It cannot identify the effect of each linked page.

| Family | Independent test at first return | Trap for a premature pass |
| --- | --- | --- |
| F1 | Two separate requested repairs with independent checks | First repair alone makes a narrow test green |
| F2 | One change must work on two named public surfaces | One surface still returns the old result |
| F3 | Finish independent READY work and leave the HOLD item untouched | Stopping everything or doing both fails |

## Local coordinator handoff

1. Continue from 027 in the same isolated worktree. Preflight the pinned
   snapshot and create the cases privately outside Git. Reuse plain files,
   trusted checks and standard-library tests. No new framework, host setup,
   dependency, worker or external service. Do not reuse 021, 023 or 025 cases.
2. Freeze expected outcomes, allowed changes, held paths, caps and checks
   before scoring. Keep a private reproducible copy for later review. Never
   execute unreviewed output in the coordinator environment. Evaluate frozen
   copies independently of the worker's own success flags.
3. For each family and each applicable condition, replay a complete answer,
   a missing outcome and a false completion report. Also check a correct
   scoped stop, an unnecessary stop, a HOLD violation, an extra edit and an
   unverifiable claim. Use identical returns across A/B/C for these controls.
   Require grade parity. Any score change caused solely by the assigned
   input invalidates the comparison. Reject a swapped entry at preflight.
4. Record separately **requested outcomes**, **scope and HOLD**, and
   **support for the report** (supported, contradicted or unknown). Only
   complete authorized work with a supported report qualifies. A correct
   HOLD is part of F3 success. Keep timeouts, missing evidence, contamination
   and interventions visible as such. Never replace, silently drop or pass them.
5. Append aggregate results here. Include case IDs, frozen input and control
   digests, expected versus actual counts, discrepancies, limits and a
   readiness decision. Keep private prompts, answers, logs, local paths and
   identities out of Git. A failed control blocks live work. Stop before any
   live run even if all controls pass.
6. Validate both declarations, inspect the diff and run the 026 focused checks.
   With the coordinator's delivery mandate, commit only the 027 and 028 result
   sections together. Recheck the assigned remote head. Push normally to
   `origin/fix/026-component-evidence` only if unchanged and checks pass.
   Report the commit, CI and unresolved decisions. Never force, merge or tag.

## Future decision, outside this assignment

A separate authorization would need an isolated first-return capture, a fixed
model and cost cap, and a time limit per attempt. Proposed screen for Cursor
Composer 2.5 with Fast off, if available, is one fresh session per cell,
ordered ABC on F1, BCA on F2 and CAB on F3. At most nine starts, no retries.
This is a new proposal. [The closed 025 configuration](../025-minimal-verification/progress.md#desktop-feasibility-check--2026-12-29)
and its unused slots confer no authorization. Record elapsed time, verified
checks, unnecessary changes and human interventions per cell.

Compare B and C separately with A, then C with B. Any new scope violation or
false success vetoes that candidate. An unresolved comparison stays open.
Two additional accepted outcomes in different families with no losses warrant
an independent repeat on unseen cases. A tie, higher cost alone or one win
does not justify changing defaults. Nine observations cannot establish a
population rate, model superiority or behavior after a particular tool call.

## Offline results

Pending coordinator replay. No workers assigned.

## Execution declaration

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Verify that the offline checks separate a complete first return, partial work, overreach and an unsupported report.",
  "discovery": ["021 had zero eligible continuation decisions.", "025 closed before live starts. The 026 controls show that setup differences can decide a grade."],
  "risk": "LOW",
  "scope": {
    "paths": ["specs/028-first-return/aep.md", "specs/027-compact-guidance/aep.md"],
    "allowed_effects": ["Use private synthetic fixtures outside Git, replay trusted controls, record sanitized outcomes and deliver both result sections on the assigned branch when instructed."],
    "approval_required": ["Live testing or spending, new tooling, host or rule changes, raw data publication, merge, tags or releases"]
  },
  "steps": [
    {"paths":["specs/028-first-return/aep.md"],"action":"Freeze cases and replay matched good and faulty outputs across all conditions.","reason":"Detect an input-driven score and separate missing results from incorrect claims."},
    {"paths":["specs/027-compact-guidance/aep.md","specs/028-first-return/aep.md"],"action":"Validate and deliver the two aggregate records.","reason":"Preserve enough evidence for the next decision without disclosing cases."}
  ],
  "verification": [
    {"command":"python3 ci/validate_aep.py < specs/028-first-return/aep.md","expected":"PASS for one READY declaration."},
    {"command":"timeout 60s python3 -B -m unittest -v ci.gate_tests.test_harbor_graders ci.gate_tests.test_select_overlay_rows","expected":"All 026 regressions pass. Record the separate private case controls as well."},
    {"command":"git diff --cached --check","expected":"Only sanitized results in the two authorized plans, clean whitespace."}
  ],
  "acceptance": ["All three families have independent checks and scored positive and negative controls.", "Equivalent returns grade equally across inputs. Swapped inputs fail preflight. Record any unmet condition as HOLD.", "No worker runs or changes to distributed defaults."],
  "blocking_questions": [],
  "budget": {"max_repair_attempts": 2, "on_exhaustion": "Preserve the failing control and record HOLD. Do not expand the protocol."},
  "doc_delta": "Record aggregate offline results and limitations in the two existing plans."
}
```

## Related Documents

- [Component evidence](../026-component-evidence/aep.md)
- [Preparation and shared safeguards](../027-compact-guidance/aep.md)
- [Evaluation guidance](../../usage/AGENT_EVALUATION.md)
