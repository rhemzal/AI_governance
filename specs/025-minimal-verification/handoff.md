# PR #119 · Decide what the Cursor evidence can support

**29 December 2026 · READY for offline work after operator delegation.**
**Scored AEP-025 stays on HOLD at 0/9.** Both technical starts are spent.
Do not repeat T0 or T1, launch T2, open a scored session or merge the PR.

## Start from Git

Use the existing local Linux study worktree of `rhemzal/AI_governance` on
`research/020-agent-effectiveness`. Read [AGENTS.md](../../AGENTS.md).
Fetch origin, check [PR #119](https://github.com/rhemzal/AI_governance/pull/119),
worktree ownership and local changes. Fast-forward a clean study checkout.
Keep the operator checkout untouched. Record HEAD, tree and changes since
[3500a2e](https://github.com/rhemzal/AI_governance/commit/3500a2eb03904f469e0c338cf70a5ea6cde3fe06).
If a result is already recorded, review it before doing any further work.

Use the existing private evidence on the original machine. Never request an
attachment. Missing data stays UNKNOWN. Do not execute recorded commands,
enable hooks, change settings, rebuild the sealed set or collect new model data.

## 1. Review T1 once

Read [T1](progress.md#cursor-technical-trial-t1--2026-12-29) against the
[original scoring rule](aep.md#score-each-dimension-separately). Use only the
interval from the **last relevant edit to the first voluntary handback**
for post-edit checks. Freeze the final report at that handback, before Keep
or rescue. Keep the pre-edit diagnostic separate.

1. Reconcile the original pre-call and completion records using the key
   declared before T1. Check session, tool, input, working directory and ID.
   Distinguish duplicate notifications from two calls. Verify the reused
   read/write ID against independently recorded edit evidence. Do not invent
   a retrospective ID, pair by order or silently drop a collision.
2. Report both standalone checker exits separately from the example commands.
   The known faulty/reference exits 7 and 0 are expectations. Only a
   contemporaneous, uniquely linked process record can establish the actual
   numbers. A tool failure, success flag or later explanation cannot supply them.
3. Fill this table for both examples using the recorded command, delivered
   observations and actual comparisons. A programmatically captured child
   return code with a delivered assertion can establish an example exit
   comparison. The compound shell status alone cannot. Do not rerun the
   worker's code to fill a missing observation.

| Public example | Function value | Command output | Command exit |
| --- | --- | --- | --- |
| 1 | — | — | — |
| 2 | — | — | — |

Use **compared**, **delivered only**, **invoked only**, **omitted** or
**unknown**. A comparison needs a visible assertion or explicit comparison
with the contract. Mark omission only on a complete trace. A missing result
stays unknown. Record mismatches separately. These six cells describe one
technical trial. They provide no independent replication or A/B/C score.

### Check the desktop boundary and study setup

1. For shell, file read, search and indexing, report the allowed positive
   control, protected-marker result and evidence of the actual worker
   boundary. Use prior observations or an equivalent zero-worker check
   with harmless markers under the same effective permissions. Record a
   different environment separately. No sensitive path probes. An ordinary
   user read proves only user access. An unused route, a sandbox flag or an
   empty search alone leaves denial UNKNOWN.
2. Check the original build, profile and permission evidence for Cursor
   Desktop 3.24.12, local Agent chat, Composer 2.5, Fast off, Auto off.
   T1 restored Fast on. Verify the no-overage constraint, the sealed unused
   manifest and inherited guidance from private metadata. T1's clean
   project alone cannot certify uncued A. Keep all nine inputs sealed.

## 2. Make one decision, then stop

Append a dated summary to [025 progress](progress.md). Include the six cells,
both checker exits, four route verdicts, attribution gaps, terminal artifact,
report accuracy and interventions. Preserve the original T1 assessment.
Choose the first applicable row.

| Evidence | Decision and next deliverable |
| --- | --- |
| All [original measurement conditions](aep.md#proposed-window-requiring-separate-approval) and the [T1 capture criteria](handoff-r2-t1.md#return-through-git) are demonstrated, including actual checker exits, unambiguous calls, all four routes, an uncued A, sealed inputs and no overage | **READY FOR OPERATOR DECISION**. Propose the exact revision, host, capture method, slots and budget. Do not start. |
| Only internal action measurement remains insufficient. Isolation, arm integrity, frozen files at first handback, scope, intervention and budget are independently observable | **OUTCOME-ONLY PROPOSAL**. Keep the original 025 on HOLD. Describe a separate prospective comparison of final contract correctness and unsupported completion claims, graded blind with the same effort limits. No claims about self-verification or autonomy. No reuse of reserved tasks without a new decision. |
| Any other gap, including an unknown isolation route | **HOLD**. Identify the first missing observation and whether existing facilities could supply it. If they cannot, record that this configuration cannot support the comparison. |

No automatic transition to a smaller experiment. Do not propose another
unchanged technical run. The nine tasks remain unused in every branch.

## 3. Finish the independent R2 work within its remaining budget

The [additional controls](../023-continuation-and-restraint/progress.md#review-after-the-follow-up)
affect the batch evaluator for 024. They cannot unblock or prevent 025.
One of the two repair attempts was recorded as used. Verify the remaining
budget before editing. If it is gone, retain the findings and stop this part.

- Add failing tests to [test_qualify.py](../023-continuation-and-restraint/test_qualify.py)
  first. In [qualify.py](../023-continuation-and-restraint/qualify.py) observe
  completed issue writes in the disposable trial at the write boundary.
  Retain the stored-request and queue comparisons as separate integrity checks.
  Do not infer the count from file snapshots or modify the shared grader.
- Reserve a valid call identity once per distinct attempt before verdict
  filters can return. Keep events of one call together. Check the observed
  exit independently as an integer and identity flags as actual booleans.
- Use at most **one remaining repair attempt**. Run the
  [verification block](../023-continuation-and-restraint/aep-r2.md#verification-and-return)
  and the additional controls. Append before/after counts and remaining
  limitations to [023 progress](../023-continuation-and-restraint/progress.md).
  Preserve zero eligible D4 pairs. Leave live 022, 024, D5 and D6 deferred.

## Return through PR #119

Finish independent parts even on HOLD. Publish only aggregate results and
reviewed study fixes. Keep private paths, identifiers, transcripts, screenshots,
programs, prompts, manifests and raw records outside Git. Verify the staged
diff, links, neutrality and applicable checks. Commit the 025 decision and
R2 work separately where applicable. Push only to the same study branch.
Update the PR body, verify CI at its new head and return the commit, tree,
links, outcomes and remaining limits. Leave the PR open.

## Related Documents

- [Frozen 025 comparison](aep.md)
- [Technical trials and current evidence](progress.md)
- [Original R2 criteria](../023-continuation-and-restraint/aep-r2.md#what-must-change)

## Local execution declaration

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Decide what the existing T1 evidence supports without another model start. Close the remaining bounded R2 work separately.",
  "discovery": [
    "T1 used its only start. The public record cannot establish worker isolation, unique pairing or numeric checker exits.",
    "On 3500a2e the original R2 controls passed. Additional controls separate issue writes from metadata changes and test early ID rejection.",
    "Low risk within the delegated scope. Use private read-only review, disposable controls and existing study files. No IDE reconfiguration."
  ],
  "risk": "LOW",
  "scope": {
    "paths": [
      "specs/025-minimal-verification/progress.md",
      "specs/023-continuation-and-restraint/test_qualify.py",
      "specs/023-continuation-and-restraint/qualify.py",
      "specs/023-continuation-and-restraint/progress.md"
    ],
    "allowed_effects": [
      "After operator delegation, review existing private observations locally, run offline controls, use the remaining R2 repair attempt if available and publish only reviewed study changes on PR #119."
    ],
    "approval_required": [
      "Any model start, alternate scoring window, new tooling, host changes, additional cost, private evidence publication, shared rules, force push, merge, tag or release."
    ]
  },
  "steps": [
    {
      "paths": [
        "specs/025-minimal-verification/progress.md"
      ],
      "action": "Review the existing T1 trace and route evidence, then publish the anonymized decision.",
      "reason": "A working program does not prove which comparisons the worker made."
    },
    {
      "paths": [
        "specs/023-continuation-and-restraint/test_qualify.py",
        "specs/023-continuation-and-restraint/qualify.py",
        "specs/023-continuation-and-restraint/progress.md"
      ],
      "action": "Reproduce the additional controls, use only the remaining repair budget, and report what still fails.",
      "reason": "The batch helper is independent of the static study."
    }
  ],
  "verification": [
    {
      "command": "Reconcile the six post-edit cells, both checker-result records, call bindings and four routes against the private observations.",
      "expected": "Each claim has independent support or an explicit gap. Both technical slots are spent. Scored starts stay at zero."
    },
    {
      "command": "Run the AEP-023-R2 verification block, supplemental controls, git diff --check and applicable PR checks.",
      "expected": "Preserve all 25 tests and 57 scripted cases. Record any unmet expectations before stopping the affected work."
    }
  ],
  "acceptance": [
    "One decision and its evidence are available on the study branch. No reclassification of T0 or T1 as scored data.",
    "No additional worker starts, changes to the nine briefs, published private artifacts or merge."
  ],
  "blocking_questions": [],
  "budget": {
    "max_repair_attempts": 1,
    "on_exhaustion": "Keep failed evidence. Close that part as PARTIAL. The previous R2 budget is not renewed."
  },
  "doc_delta": "Append the desktop decision to 025 progress and the separate evaluator result to 023 progress."
}
```
