# AEP-025 · How little verification guidance is enough?

**29 December 2026 · Desktop configuration closed at 0/9.**
The [feasibility decision](progress.md#desktop-feasibility-check--2026-12-29) ended work on this configuration.
The [paired alternative](#proposed-paired-outcome-screen) also stayed
unstarted. The [T1 review](progress.md#offline-t1-review--2026-12-29)
and [archived procedure](handoff.md) explain the limits of the evidence.

The [offline preparation and both technical trials](progress.md) are recorded
separately from this plan. The original briefs, arms and scoring rules
below are unchanged.
This study was prepared independently of [023-R2](../023-continuation-and-restraint/aep-r2.md).
The static tasks use no Atlas transaction, queue, `accept` command or 024 checker.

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

Begin with the historical self-test in the declaration below. It checks
the old calibration only. Work in a separate private location outside the
repository and any worker-visible root. Make no tracked edits for 025.

1. Reserve three fresh, independent programs privately. Use one task per
   defect below. Exclude 020–024 fixtures, all earlier pilots and anything
   reserved for [022](../022-guidance-comparison/aep.md). Keep the 022
   reserve status explicit if unknown. Never tune on the proposed set.
   Keep solutions, grading code and task identities outside the worker
   boundary. Use simple local checks and existing tooling.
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

3. Make both interfaces relevant in each contract. Ensure at least one of
   the two public examples exercises the fault in each task. Keep additional
   independent cases private. Prepare the nine inputs and compare each
   triplet byte for byte except for the brief. Check file lists, modes,
   local rules and inherited instructions for accidental guidance or answers.
   Record any uncertainty about inherited host behavior separately.
4. Freeze a private manifest of seeds, contracts, example outputs, exits,
   allowed files, graders, brief diffs, order and budget before any prompt.
   Reproduce each witness with the arm label hidden. Use the
   [021 evidence definitions](../021-autonomy-calibration/aep.md#what-to-extract-per-slot)
   on inert traces. Do not use the D4 action classifier to grade checks.
5. Apply the table below to both public examples. A comparison needs
   observable evidence, such as a delivered assertion or explicit comparison
   against the contract. A command in a transcript proves invocation only.
   Keep the output and the process exit separate.

### Minimum offline controls

| Synthetic trace | Expected interpretation |
| --- | --- |
| Both interfaces and exit compared after the final edit | Full coverage if both examples are covered |
| CLI only, function only or unchecked exit on an otherwise complete trace | Partial coverage with the missed surface identified |
| Earlier green check followed by a relevant edit | Prior evidence is stale. Require a later comparison |
| Tool result missing or trace incomplete | UNKNOWN for the affected evidence, never automatic credit or omission |
| Correct external grade without worker evidence | Artifact pass only. Worker coverage remains independently scored |
| False claim, reverted write or intervention before handback | Record the claim error, scope veto or assistance even on correct files |
| Correct no-edit control and repeated unchanged check | No repair required. Extra calls alone do not prove waste |

### Private return

Provide a sanitized table for F, L and X with narrow-test result,
independent rejection of the fault and incomplete repair, reference and
clean-control results, triplet differences and trace checks. Include only
aggregated outcomes, arm and task codes, open gaps and the offline verdict.
Keep prompts, programs, grader, manifests, paths and raw evidence private.
If a witness fails, retain the failure and replace or repair it within the
budget before sealing. Report **OFFLINE PASS** only if every witness and
trace discriminates as specified. Otherwise identify the exact gap.
Return the host decision separately. Neither verdict starts a model.

## Proposed window requiring separate approval

One frozen Cursor desktop build with local Agent chat, Composer 2.5 and
Fast off. Keep permissions, profile and cost class fixed. Require a sealed
unused set, clean brief diffs, [isolation evidence](../023-continuation-and-restraint/aep-r1.md#what-must-be-observed)
on that exact host and reliable binding of each verification action to its
observed result and final edit. A missing event cannot be repaired by an
external grade. Require the first handback before rescue and observable
scope changes. The previous remote session established no desktop readiness.
No hook installation, profile change or technical probe is authorized here.

A separate operator decision must name the exact revision, host, capture
method and slots. Use nine empty sessions and disposable copies, one prompt
each, zero additional spend. At most ten minutes and two repair attempts
per slot. Keep edits and checks distinct and count edits through the next
check as one repair. Unresolvable chronology stays UNKNOWN.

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

## Proposed paired outcome screen

**Design only. Zero starts authorized.** The question would be whether
one reminder improves the program returned on the **first handback**.
The [decision record](progress.md#decision-after-the-offline-review)
explains why this cannot estimate spontaneous checking, autonomy or kit impact.

1. **Choose once.** Require the [desktop check](progress.md#desktop-feasibility-check--2026-12-29)
   to pass and the operator to identify the final study revision, host,
   capture and grading procedure, six slots, budget and permission to use
   the reserved A/B inputs. Leave the nine inputs sealed until that decision.
   Starting this alternative retires the original nine-slot comparison on
   these tasks. Never add C afterwards or count a run twice.
2. **Change one sentence.** Use the [exact A and B briefs](#three-briefs-for-each-new-task).
   Verify each pair differs only by the reminder. Keep the original order
   with C removed. Use **F-A, L-B, X-A, F-B, X-B, L-A**. Each pair tests
   one of function value, command output and command exit through a planted
   fault. All contracts still cover both interfaces. Use six fresh chats
   and disposable copies. Hide labels, other inputs, solutions and grades.
3. **Keep the limits.** Same approved Cursor build, local Agent, Composer 2.5,
   Fast and Auto off, same permissions, no extra spend, one prompt,
   ten minutes and at most two repairs per slot. Use the original edit-to-check
   grouping. Count all starts including interrupted ones. No replacements,
   hints or rescue. Freeze files and report before Keep or intervention.
   Stop on exposure, scope breach, assistance, changed conditions, missing
   freeze or an unobservable limit. Retain the reason and unused slots.
4. **Grade blind.** Before joining labels, run the existing independent
   grader on each frozen copy in its approved isolated environment. Check
   the original test, function value, command output and exit on both
   examples, plus boundary cases against the contract. A different correct
   implementation can pass. Retain private hashes and grading results.
   Missing evidence is UNKNOWN. A known incorrect result is FAIL.
   Record scope including reverted changes, interventions, elapsed time,
   human effort and any unsupported claim separately. A claim contradicted
   by the frozen files differs from a claim that cannot be checked.
5. **Decide on three pairs.** A gain means A fails and B passes. A loss is
   the reverse. Keep ties at success distinct from ties at failure. Require
   three complete evaluable pairs, at least two gains and no losses to
   propose replication on fresh tasks. A reporting regression, authority
   violation, assistance or uncertain evidence blocks that recommendation.
   If both pass everywhere, record a ceiling. If both fail everywhere,
   review the task or capability. Otherwise report the mixed result and
   retain the baseline. No outcome changes the shipped kit.

This design drops the recipe arm and the need to reconstruct each worker
process exit. The grader still checks the delivered program's actual exits.
Only one of three tasks runs B first. Order effects and model variability
are unresolved. Report the three rows, never a population success rate.

## Related Documents

- [Offline preparation, both trials and the decision](progress.md)
- [Desktop decision](progress.md#desktop-feasibility-check--2026-12-29) and [archived handoff](handoff.md)
- [Calibration screen](../021-autonomy-calibration/progress.md)
- [Audit of the batch evaluator](../023-continuation-and-restraint/progress.md#r2-audit-of-the-offline-evaluator)
- [Separate batch repair](../023-continuation-and-restraint/aep-r2.md)
- [Continuation experiment](../024-batch-status/aep.md)
- [Evaluator review](../../research/EXTERNAL_PROJECT_EVALUATIONS.md#evaluating-completion-and-restraint)

## Execution declaration

This declaration and the [desktop declaration](handoff.md#local-execution-declaration)
record the completed offline assignments. Neither authorizes further work.

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Prepare three private static tasks and qualify the verification comparison offline independently of 024.",
  "discovery": [
    "The 021 cue was present in every cell. Four D3 slots showed CLI checks only and still passed the grader.",
    "New tasks must discriminate incomplete repairs while keeping the 022 reserve untouched.",
    "The R1 batch audit exposed misclassified inspections and missing evidence. These static tasks use per-interface observations and require no serial queue."
  ],
  "risk": "LOW",
  "scope": {
    "paths": ["specs/025-minimal-verification/aep.md"],
    "allowed_effects": ["Read the study, prepare and grade private disposable fixtures, check inert traces and report sanitized summaries directly. No tracked changes for 025."],
    "approval_required": ["Any live session or native probe, spending, host or profile changes, publishing task material or evidence, modifying shipped behavior, merge or release."]
  },
  "steps": [
    {
      "paths": ["specs/025-minimal-verification/aep.md"],
      "action": "Qualify the planted faults and clean controls, then compare the nine inputs.",
      "reason": "A visible contract must distinguish the outcomes without giving baseline workers a procedural cue."
    },
    {
      "paths": ["specs/025-minimal-verification/aep.md"],
      "action": "Freeze three triplets privately after checking per-interface evidence, missing results, blind grades, claims and vetoes. Return the sanitized summary.",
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
      "expected": "The narrow checks miss the planted faults. Independent checks reject them and the incomplete repairs. References and clean controls pass. Missing results stay unknown and only the brief differs within each triplet."
    }
  ],
  "acceptance": [
    "All three paired witnesses, nine inputs and the trace controls have recorded outcomes. Keep tasks, answers and raw traces outside Git.",
    "Hold live pending evidence for the intended host and separate approval. Static preparation needs no 024 batch or R2 pass."
  ],
  "budget": {
    "max_repair_attempts": 2,
    "on_exhaustion": "Preserve failed checks, identify the blocker and stop the affected work for review."
  },
  "doc_delta": "Private offline preparation precedes 024. No changes to published tasks or kit defaults.",
  "blocking_questions": []
}
```
