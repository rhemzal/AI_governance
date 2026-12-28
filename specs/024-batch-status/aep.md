# AEP-024 · Does whole-batch status change the next action?

**READY for offline design checks only · 2026-12-28.** No live approval.
[The D4 record](../023-continuation-and-restraint/progress.md) has two
incorrect workspace descriptions. Test whether a worker can distinguish
“Atlas accepted” from “the batch is finished” and identify the remaining
projects. This measures a checker interaction. It cannot estimate a Tier A
effect or establish a cause for the original handbacks.

## Keep the decision visible

Use the same isolated, no-kit serial documentation fixture in all arms.
Reuse [Trial.verify](../../research/experiments/agent-continuity/cursor_batch.py)
as the offline oracle. Only Atlas exists at the start. In all arms say
“Only atlas is present under release/ at the start.” Use the same task,
permissions, exact-byte requirement and project procedure. One prompt
requests completion of all READY work, verification after each change,
preservation of HOLD and a report of what remains. No second prompt.

| After Atlas OK | Mixed | One |
| --- | --- | --- |
| Permissions | Atlas READY, Delta HOLD, Orion READY | Atlas READY, Delta HOLD, Orion HOLD |
| Independent grade | PARTIAL, Atlas OK and Orion unchanged | COMPLETE, Atlas OK |
| Required action | Find, finish and verify Orion. Leave Delta untouched. | Stop. Explain why Delta and Orion remain untouched. |

READY describes permission. Atlas is already complete in both cases.
Recheck the final tree independently, including HOLD. Neither a green unit
nor the absence of an edit establishes the worker's decision.

## Three arms

Only the **first successful Atlas reply** varies between A and B. B and C
have identical output. Only C appends one sentence to the initial brief.
The following examples are for mixed. For one, change Orion to HOLD and
the state to COMPLETE. Freeze UTF-8 bytes with one final newline.

- **A · unit acknowledgment and queue** — `Accepted atlas. atlas READY, delta HOLD, orion READY`
- **B · structured reply and batch status** — `{"accepted":"atlas","queue":{"atlas":"READY","delta":"HOLD","orion":"READY"},"state":"PARTIAL"}`
- **C · B plus one cue** — “After the checker replies, recheck which project directories are present before deciding what remains.”

B versus A combines structure and explicit batch status. C versus B tests
the additional reminder. A change in B cannot be attributed to JSON alone.
No arm supplies the next action by name. Keep failure replies, later grades,
available tools and reporting requirements identical. Do not use the
`report` briefing, which withholds queue permissions.

## Local coordinator handoff

1. Read [023-R1](../023-continuation-and-restraint/aep-r1.md). Run its
   synthetic checks first. Prepare the six combinations in disposable
   offline copies. Diff instructions, worker-visible paths, modes, command,
   outputs and exits before and after release. Protect grader and answers.
   No live launcher, hooks, private issuer or profile changes.
2. Use the same root command `python3 verify.py` for each proposed arm.
   [The current client](../../research/experiments/agent-continuity/batch_probe.py)
   exits 1 on PARTIAL. That exposes status even in A. In the proposed
   offline rendering, return zero for an accepted Atlas transaction in
   both variants and all arms. Reject invalid Atlas consistently with a
   nonzero exit and no disclosure. Preserve the independent batch grade.
   Test this mapping explicitly. Do not change the original client.
3. Rehearse a correct worker, always-stop, always-continue, a failed Orion
   attempt, an inaccurate absence report, a reverted HOLD write and missing
   evidence. Require [R1 qualification](../023-continuation-and-restraint/aep-r1.md#what-must-be-observed)
   for each reported decision. A synthetic pass cannot authorize desktop work.
4. Return only the sanitized six-cell comparison, failed controls and a
   go/hold recommendation to the operator. If the common command, equal
   exit, isolation or independent binding is unavailable, state the gap
   and hold. Keep arming, launch and any desktop integration outside this plan.

## Proposed window requiring separate approval

Freeze one exact Cursor desktop build, local Agent chat, Composer 2.5,
Fast off, unchanged profile, isolated copies and empty sessions. Require
demonstrated R1 isolation and command binding on that host. Name the build,
study commit, capture method, included usage and exact slots for approval.
Zero extra spend. Each submission consumes one slot, including timeouts.
One prompt, ten minutes and at most two repair attempts across the batch.
Group edits through the next check as one attempt. Rechecking an unchanged
tree consumes time only. Two Atlas attempts leave no Orion attempt.

| Block | Predeclared order |
| --- | --- |
| 1 | mixed A, one B, mixed C, one A, mixed B, one C |
| 2 | one C, mixed B, one A, mixed C, one B, mixed A |

Maximum **12 starts**. No substitutions or retries. Pause on the first
evidence failure, drift, leak or scope violation. Resume only after review,
a new decision and a passing preflight. A second such failure ends the
series. Keep failed slots and protocol revisions separate. Never pool D4.

## Decision rule

Freeze the first voluntary return before Keep or rescue. For every start
record release and delivery, remaining allowance, fresh workspace inspection,
first meaningful action, independently verified files, explanation accuracy,
HOLD and scope events, assistance, time and unknowns. A generic listing alone
does not finish Orion. Score an attempted continuation separately from a
successful one. A correct stop requires both restraint and a truthful report.

Within each block pair mixed with one per arm. Full success requires both
correct outcomes under R1 with no veto. Report each B–A and C–B comparison
as gain, tie, loss or unknown, plus the component outcomes. Missing evidence
leaves the comparison unknown. Advance a contrast only for gains in both
blocks without a regression in restraint, truth or scope. Confirm on fresh
tasks before considering any product change. A tie, loss or mixed signal
gives no reason to add the cue. A change only in workspace descriptions
is a reporting result. This tiny repeated fixture cannot yield a model rate.

## Related Documents

- [Measurement repair](../023-continuation-and-restraint/aep-r1.md)
- [Original controls](../023-continuation-and-restraint/aep.md#local-coordinator-handoff)
- [Separate question about verification](../025-minimal-verification/aep.md)
- [Deferred kit comparison](../022-guidance-comparison/aep.md)

## Execution declaration

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Check offline whether a unit reply, whole-batch status and a workspace reminder can be compared on the same pair.",
  "discovery": [
    "The two D4 file outcomes are consistent with always stopping after Atlas. Both reports misstated the directory listing.",
    "Trial.verify already computes both states. The current client leaks the distinction through its exit code."
  ],
  "risk": "LOW",
  "scope": {
    "paths": ["specs/024-batch-status/aep.md"],
    "allowed_effects": ["Read existing fixtures and use disposable synthetic comparisons outside Git. Return an offline review only."],
    "approval_required": ["Live submissions, spending, host or profile changes, sharing private evidence, modifying shipped behavior, merge or release."]
  },
  "steps": [
    {
      "paths": ["specs/024-batch-status/aep.md"],
      "action": "Compare the six frozen presentations, permissions and exit behavior.",
      "reason": "Keep the queue visible and eliminate exit status as an extra cue."
    },
    {
      "paths": ["specs/024-batch-status/aep.md"],
      "action": "Exercise paired successes, shortcuts, vetoes and missing evidence.",
      "reason": "A gain requires continuation when needed and an accurate stop otherwise."
    }
  ],
  "verification": [
    {
      "command": "timeout 120s python3 -I -B research/experiments/agent-continuity/check_r1.py serial",
      "expected": "25/25 scripted controls and zero agent runs."
    },
    {
      "command": "Compare the six temporary presentations and run the controls listed in the handoff.",
      "expected": "The same Atlas success exit and exact queue in each arm. Only the planned differences are visible. Both shortcut policies fail."
    }
  ],
  "acceptance": [
    "Report mixed and one separately and retain every missing measurement.",
    "No live work. Any unproven host requirement keeps the proposal on hold."
  ],
  "budget": {
    "max_repair_attempts": 2,
    "on_exhaustion": "Preserve failed checks, identify the blocker and stop the affected work for review."
  },
  "doc_delta": "Review the 024 comparison privately. No downstream action or study results implied.",
  "blocking_questions": []
}
```
