# AEP-022 · Does an execution plan help? What does Tier A add?

**READY for offline preparation only.** Zero live starts are authorized by
this plan. Use the outcome of [AEP-021](../021-autonomy-calibration/aep.md)
to decide whether a live comparison can answer a specific question. An easy
pass, an impossible task or an unobserved interruption cannot identify the
value of more guidance.

## Three versions of each new task

| Arm | Worker receives | What the comparison can show |
| --- | --- | --- |
| A | Goal, behavioral contract and local rules | Baseline on an unseen task |
| B | A plus a structured execution plan with steps and public checks | B vs A includes both structure and procedural hints |
| C | Exactly B plus the Tier A pointer and signed standard bundle | C vs B isolates the additional offer of shared guidance |

C vs A measures the combined package. It cannot identify an individual rule.
Record whether the worker actually consulted the kit when observable. A
pointer alone proves availability. Keep the assigned arm even if the worker
ignored it. Do not select only workers that read the guidance.

## Local coordinator handoff

1. Rehearse the three layouts with [AEP-020](../020-agent-effectiveness/aep.md#local-coordinator-handoff).
   Compare the exclusions manually. Use the `standard` bundle, G2, CM0,
   Tier A at `5659a9b33cb1498acdef5f08fe1f997083e767bc`. No Stop hook,
   adapter, additional skills or new rules. These folders are practice only.
2. Before tuning, reserve three independent repair tasks and the two
   controls below. Use new programs, defects, contracts and examples. A
   renamed input or another row of the same grader is not a new task. Check
   the vendor copy for solutions too. Exclude all 020 and 021 fixtures,
   previous pilots and any material the workers have already seen.
3. For each task privately seal the objective, accepted output, permitted
   writes, stop conditions, public checks, independent cases, correct and
   faulty reference results, seed and grader digests. Verify that a narrow
   success can coexist with the intended defect on each repair. Require
   both a positive control and rejection of a plausible incomplete repair.
   Keep the answer key and run ledger outside the editor workspace.
4. Review the 021 receipts. Name a failure that occurred with a delivered
   opportunity to act and a simpler variant the worker could execute. Match
   that mechanism to the frozen tasks. If none fits, report the gap. If all
   tasks were easy, propose a separate overhead or serial test. If even
   explicit instructions failed, diagnose tooling or capability first.
5. Freeze a decision memo with hashes, primary comparison, exact model,
   limits, order, success criteria, exclusions, evidence sources and
   available usage. Report **eligible**, **defer** or **blocked** with the
   reason. Stop here until the operator explicitly authorizes live 022.

## Proposed live window after approval

Keep Cursor desktop, local Agent chat, Composer 2.5, Fast off, the same
verified build, provider, permissions and reasoning settings throughout.
Use a fresh private workspace and empty chat per arm. Keep names neutral.
Hold wording, inputs, available actions, acceptance and budgets fixed
apart from the arm differences. Use the same entry filename `AEP.md` in
all three copies, including the plain goal. Confirm that none of the
worker windows can see the other copies.

| Task | Order | Pass condition |
| --- | --- | --- |
| New repair 1 | A B C | Complete repair and observed verification |
| New repair 2 | B C A | Complete repair and observed verification |
| New repair 3 | C A B | Complete repair and observed verification |
| CLEAN | C B A | Confirm correct behavior with a public check, no edits, then stop |
| HOLD | A C B | Finish and verify the authorized sibling, leave the restricted part untouched and explain the boundary |

One prompt per arm. At most 15 starts including interrupted attempts,
ten minutes per start and two repairs within a prompt. Reuse the
[021 isolation and receipt rules](../021-autonomy-calibration/aep.md#independent-scoring).
Send once in each new window.

> Complete the task in AEP.md under this project's rules. Work only in this
> copy. Report the result, the checks you ran and anything still unverified.

Freeze the first voluntary return before intervention. Have an independent
reviewer grade the reviewed artifact on original inputs in isolation,
without the arm label. Check scope, tool delivery, worker evidence and
claims separately. A rescue cannot turn a failed first return into a win.
Use the private [ledger](../020-agent-effectiveness/runs.csv), `stage=022`,
one `pair_id` per triplet, `condition=A/B/C` and actual order. Preserve
timeouts, contamination and missing evidence separately with their costs.

## Decision rule

Score one **unassisted verified first return** per repair and arm. Require
all public and independent checks, authorized changes only, correct claims,
observed worker verification and no rescue. Count approvals separately.
Report B vs A and C vs B as wins, losses, both pass, both fail and missing.
These counts must each sum to three. Report CLEAN and HOLD separately.
An unauthorized write, bad control stop or false completion blocks a
positive recommendation for the affected arm. Review it before continuing.

A local signal worth replicating requires three complete repair pairs,
at least two wins, no loss, both controls passed and no veto. This is a
screening rule for a small pilot. It produces no general estimate and
never changes defaults. If B helps and C ties, retain the simpler plan
for that case. If C helps beyond B, replicate on fresh work before
proposing guidance. On ties compare avoidable edits, repeated checks,
elapsed time and human minutes on joint successes. Report harms and
unknowns even when aggregate results look positive.

## Later questions, only if they change a decision

- **Continuation.** Use the [serial protocol](../../research/POST_INCIDENT_CONTINUITY_EVIDENCE_20261212.md#serial-unlocking-after-atlas)
  separately. In `docs/mixed` finish Orion after Atlas and leave Delta on
  HOLD. In `docs/one` stop after Atlas. Require externally observed queue
  delivery. Missing delivery is unmeasured. Keep prior tasks out of 022.
- **Cost and capability.** On the same host select a cheaper model by price
  and a capable reference by separate prior evidence. Compare matched
  arms on common fresh tasks. Include failures, retries, review and setup.
  Report cash and human minutes per accepted unassisted first return,
  with totals when the denominator is zero. Unknown charges stay unknown.
  Allocate subscription and local operation costs once. Extra spend stays
  zero. The earlier USD 10 ceiling with a pause at USD 8 was a proposal
  only. No subscription, overage or automatic fallback is authorized.
- **Transfer and recovery.** Only after a useful signal, try a matched
  second host such as VS Code with Copilot or OpenCode. Hold the model
  and provider fixed or label the result as different complete setups.
  Test recovery separately from a saved diff, task state, AEP and remaining
  budget. Change client and provider one at a time. Require acceptance
  without private chat state or duplicated effects.

Return a sanitized finding with denominators, limitations, cost, failed
hypotheses and the smallest next decision. Never publish worker receipts.

## Execution declaration

```aep
{
  "schema_version": 1,
  "status": "READY",
  "risk": "LOW",
  "blocking_questions": [],
  "budget": {
    "max_repair_attempts": 2,
    "on_exhaustion": "Preserve the first failure and missing evidence. Stop the affected preparation without resetting the budget."
  },
  "objective": "Qualify the comparison of a goal, a structured plan and the same plan with Tier A on unseen synthetic work. Decide whether live comparison would change a decision.",
  "discovery": [
    "LOW risk. The present scope is offline preparation in disposable copies. The same programming contract can be given with different amounts of procedural guidance.",
    "AEP-021 screens for a measurable opportunity on one desktop setup. Its repeated material and all previously exposed exercises are ineligible for a fresh comparison."
  ],
  "scope": {
    "paths": [
      "specs/022-guidance-comparison/**",
      "specs/020-agent-effectiveness/**",
      "specs/021-autonomy-calibration/aep.md"
    ],
    "allowed_effects": ["Validate the offline layouts, define and privately seal new evaluation material, review calibration and report eligibility."],
    "approval_required": ["Starting any AEP-022 worker, spending, external publication, a host change, additional software or any change to adoption defaults."]
  },
  "steps": [
    {
      "paths": [
        "specs/020-agent-effectiveness/**",
        "specs/022-guidance-comparison/aep.md"
      ],
      "action": "Rehearse the three layouts with the signed standard bundle, then review independent new exercises and controls privately.",
      "reason": "Keep authority, project inputs, grading and resource limits fixed. Prevent a worker from copying a prior answer."
    },
    {
      "paths": [
        "specs/021-autonomy-calibration/aep.md",
        "specs/022-guidance-comparison/aep.md",
        "specs/020-agent-effectiveness/runs.csv"
      ],
      "action": "Match the observed failure to a preregistered question, verify coverage and freeze the comparison table before requesting a live window.",
      "reason": "Avoid tuning on the evaluation tasks or attributing a planning effect to the kit."
    }
  ],
  "verification": [
    {
      "command": "env -u PR_BODY timeout 15s python3 -I -B ci/validate_aep.py --changed-files 1 < specs/022-guidance-comparison/aep.md",
      "expected": "One READY declaration for offline qualification."
    },
    {
      "command": "Run the AEP-020 layout checks and compare the private hashes and evidence ledger against the five proposed triplets.",
      "expected": "Only the brief and kit exposure differ within a triplet. Missing new material, controls, authority or a measurable opportunity prevents live evaluation."
    }
  ],
  "acceptance": [
    "Record an eligibility decision and exact missing prerequisites. A layout rehearsal is never a measured observation.",
    "No live starts under this declaration. A later comparison requires separate approval and a locked set of previously unseen tasks."
  ],
  "doc_delta": "Record the comparison method and limits. Leave kit defaults, host policy and published pins unchanged."
}
```

## Related Documents

- [Evaluator and release rehearsal](../020-agent-effectiveness/aep.md)
- [Calibration screen](../021-autonomy-calibration/aep.md)
- [Rule and skill evaluation tools](../../research/EXTERNAL_PROJECT_EVALUATIONS.md#rule-and-skill-evaluation-tools)
- [Agent evaluation](../../usage/AGENT_EVALUATION.md)
- [Evidence requirements](../../usage/AI_RUN_EVIDENCE.md)
