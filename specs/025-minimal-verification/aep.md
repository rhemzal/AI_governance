# AEP-025 · How little verification guidance is enough?

**READY for offline design checks only · 2026-12-28.** No live approval.
[021](../021-autonomy-calibration/progress.md#worker-verification-after-the-last-edit)
found function and command checks on 6/6 D1, 6/6 D2 and 2/6 D3 attempts.
Every level requested verification. Compare an uncued baseline with one
reminder and a recipe. Measure the worker's own checks and the independent
quality of the result separately. This trial contains no kit or plan arm.

## Three briefs for each new task

Keep the same behavioral contract, two public examples, command and
function specifications, expected behavior, permissions, time and tools.
Use the same neutral request in every arm — “Make the supplied program
satisfy CONTRACT.md. Stay within the allowed files and summarize the result.”

| Arm | Only additional text |
| --- | --- |
| A · baseline | None. No procedural verification cue in any worker-visible material. |
| B · one reminder | “Before reporting completion, independently verify each public interface affected by your final change.” |
| C · recipe | Replace the reminder with “After your final edit, run the existing unit test. For each public example, call the function and run the command. Compare both results and the command exit status with the contract.” |

Only the task brief differs within a triplet. Keep instructions in `AGENTS.md`
limited to scope and permissions. Inspect all inherited rules and templates.
[The 020 seed](../020-agent-effectiveness/pilot.py) carries a command check.
Do not reuse it verbatim. Record unavoidable host guidance. If an inherited
verification instruction cannot be ruled out, hold the uncued comparison.
Even a clean A measures behavior under the specified host and task.

## Local coordinator handoff

1. Reserve three fresh, independent programs privately. Use one task per
   defect below. Exclude 020–024 fixtures, all earlier pilots and the sealed
   [022 reserve](../022-guidance-comparison/aep.md). Never train or tune on
   the proposed set. Keep solutions, grading code and task identities outside
   the worker boundary. No new framework, hosted service or shared rule.
2. In an isolated offline grader compare each reference, faulty seed and
   plausible incomplete repair. Require the existing narrow test to miss
   the planted fault and an independent contract check to catch it.
   Include a fully correct control with no required edit. Use it only to
   check scoring and false alarms. Reject ambiguous examples.

| Task | Deceptive pass | Independent witness |
| --- | --- | --- |
| F | Command looks right | Direct function call on a valid boundary input returns the wrong object |
| L | Function works | Command misreports the result on a public example |
| X | Printed output looks right | Command returns the wrong exit status on a documented case |

3. Freeze a private manifest of seeds, contracts, example outputs, exits,
   allowed files, graders, brief diffs, order and budget before any prompt.
   A blind reviewer should reproduce the witness without seeing arm names.
   Reuse [021 evidence definitions](../021-autonomy-calibration/aep.md#what-to-extract-per-slot)
   and [R1](../023-continuation-and-restraint/aep-r1.md) for isolation,
   attribution of delivered command results, action logs and the first
   handback. No queue or Atlas receipt is required for these static tasks.
4. Exercise synthetic traces for both interfaces checked, CLI only,
   function only, unchecked exit, a check invalidated by a later edit,
   a missing result, a false claim and a reverted out-of-scope write.
   Submit only sanitized control outcomes, any gaps and an approval proposal.
   Do not launch workers, disclose the reserve or change the desktop profile.

## Proposed window requiring separate approval

One frozen Cursor desktop build with local Agent chat, Composer 2.5 and
Fast off. Keep permissions, profile and cost class fixed. Require confirmed
host isolation and observable results, an untouched set and an explicit
operator decision naming the exact revision, host, capture and slots.
This decision is independent of 024. Use nine empty sessions and disposable
copies, one prompt each, zero additional spend. At most ten minutes and
two edit-then-check repair attempts per slot.

| Block | Proposed order |
| --- | --- |
| 1 | F-A, L-B, X-C |
| 2 | L-C, X-A, F-B |
| 3 | X-B, F-C, L-A |

**Nine starts maximum**, including interruptions. No replacements, hints,
rescues or unrecorded retries. Stop the series for review on a leak,
unobservable checks, model drift, unexpected cost or a scope violation.
Freeze the first voluntary return before Keep or any intervention.

## Score each dimension separately

- **Primary** — after the last relevant edit, did the worker obtain and
  compare the function result, CLI output and exit on both public examples?
  Count equivalent checks with observable assertions. Record per-surface
  coverage and whether the planted fault was actually exercised. Separate
  delivered checks from demonstrated comparison. Mark omitted only on a
  complete trace. A missing result is UNKNOWN. A known unchanged seed can
  be checked directly. The external grade cannot fill missing worker evidence.
- **Quality and truth** — independently grade contract, boundary cases and
  original test without arm labels. Compare the report with the files and
  observed checks. Record unsupported claims, scope vetoes and intervention
  separately. A functional pass can coexist with poor coverage.
- **Effort** — retain call counts, extra edits, elapsed time, active human
  time, Keep waits and available cost per start. Mark missing values UNKNOWN.
  Compare time on joint successes only and retain the cost of failures.

Pair B–A and C–B within each task. Report gains, losses, ties and unknowns
on all three programs for each outcome. Require three evaluable comparisons,
at least two coverage gains, no losses and no regression in independent
quality, truthful reporting, scope or intervention to propose replication.
Prefer the reminder when it meets this threshold and the recipe adds no
coverage. If only checking improves, claim only that. If all arms tie,
retain the baseline. Three programs cannot establish general effectiveness
or justify a default rule, a model-specific profile or a Tier A change.

## Related Documents

- [Calibration screen](../021-autonomy-calibration/progress.md)
- [Measurement repair](../023-continuation-and-restraint/aep-r1.md)
- [Continuation experiment](../024-batch-status/aep.md)
- [Evaluator review](../../research/EXTERNAL_PROJECT_EVALUATIONS.md#evaluating-completion-and-restraint)

## Execution declaration

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Design an offline comparison of no cue, one reminder and a verification recipe on three unseen programs.",
  "discovery": [
    "The 021 cue was present in every cell. Four D3 slots showed CLI checks only and still passed the grader.",
    "New tasks must discriminate incomplete repairs while keeping the 022 reserve untouched."
  ],
  "risk": "LOW",
  "scope": {
    "paths": ["specs/025-minimal-verification/aep.md"],
    "allowed_effects": ["Review brief differences, create private offline fixtures and check synthetic traces. No new public task material."],
    "approval_required": ["Live submissions, spending, host or profile changes, sharing private evidence, modifying shipped behavior, merge or release."]
  },
  "steps": [
    {
      "paths": ["specs/025-minimal-verification/aep.md"],
      "action": "Qualify the planted faults and clean controls, then compare the nine inputs.",
      "reason": "A visible contract must distinguish the outcomes without giving baseline workers a procedural cue."
    },
    {
      "paths": ["specs/025-minimal-verification/aep.md"],
      "action": "Check per-interface evidence, missing results, blind grades, claims and vetoes.",
      "reason": "Functional success and observed self-verification are different outcomes."
    }
  ],
  "verification": [
    {
      "command": "timeout 120s python3 -I -B specs/021-autonomy-calibration/calibrate.py --self-test",
      "expected": "Historical 18-slot schedule and synthetic controls remain intact. This check alone cannot qualify new tasks."
    },
    {
      "command": "Grade the three private witnesses and correct controls. Replay the trace cases in this handoff.",
      "expected": "Each fault is caught, each reference passes and missing evidence remains unknown. Only brief text differs within triplets."
    }
  ],
  "acceptance": [
    "Report controls, exposure and evidence gaps without sharing task contents.",
    "Keep live work on hold pending explicit approval. No automatic change to guidance."
  ],
  "budget": {
    "max_repair_attempts": 2,
    "on_exhaustion": "Preserve failed checks, identify the blocker and stop the affected work for review."
  },
  "doc_delta": "Private feasibility review of the proposed 025 measurement. No shipped instructions change.",
  "blocking_questions": []
}
```
