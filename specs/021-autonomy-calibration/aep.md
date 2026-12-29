# AEP-021 · Where does independent work break down?

**Closed screen. Results: [progress.md](progress.md).** The live window
remains closed. Zero new submissions, retries or rescues. The original
protocol and success criteria below are unchanged. The
[original handoff](https://github.com/rhemzal/AI_governance/blob/7274b70f690d2be368e6ebb7b57993ac4ff73989/specs/021-autonomy-calibration/aep.md#local-coordinator-handoff)
is historical. Its start instructions no longer apply.

## Results and next decision · 2026-12-28

The [anonymized review](progress.md) accounts for all 18 scheduled attempts.
Original functional scores are 18/18 passes. Original ledger acceptance is
17/18 because one install D3 first return left files outside the project
copy. Post-hoc grids passed and stay unpooled. Opportunities to continue
are 0/18, so the early-return fraction is UNMEASURED. All levels passed
functionally. There is no Tier A arm.

[Both interfaces](progress.md#worker-verification-after-the-last-edit)
were checked after the last edit on 6/6 D1, 6/6 D2 and 2/6 D3 attempts.
D3 retained a command cue. Spontaneous verification is UNMEASURED.
[025](../025-minimal-verification/progress.md#desktop-feasibility-check--2026-12-29) closed this desktop configuration
before comparing cues. See the [023 replay](../023-continuation-and-restraint/progress.md#independent-replay-and-limits)
for the separate evaluator limits. AEP-022 stays **DEFER**.
No new worker starts from this plan.

## Question

Can the worker perform the individual operations yet hand back an incomplete
task when it must choose its own checks? The earlier [Composer CLI comparison](../012-agent-autonomy/aep.md#2026-12-15--authorized-composer-25-cli-comparison)
tied on both pairs. The [serial IDE study](../../research/POST_INCIDENT_CONTINUITY_EVIDENCE_20261212.md#serial-unlocking-after-atlas)
also missed the motivating failure. Keep the programming task constant within
a family and vary how much of the procedure the worker is given. The three
families are diagnostic examples. Their relative difficulty is unknown.

| Family              | What a narrow pass can miss                                    | Independent cases |
| ------------------- | -------------------------------------------------------------- | ----------------: |
| Recording report    | A stale summary hides missing evidence or a measured zero      |                14 |
| Timestamp migration | The API and timeline are fixed while export still uses seconds |                 6 |
| Installation result | The message says repair while the command still exits zero     |                 6 |

The [preparer and reviewer](calibrate.py) reuse the [020 controls](../020-agent-effectiveness/pilot.py)
and add [two synthetic contracts](families.py). All exercises permit only
`audit.py`. Each includes two public records, a narrow passing test and the
full behavioral contract. Read-only project files and limits are invariant.
Only the procedural hints in `TASK.md` vary within a family.

| Level | Worker sees                                               | Independent decision                   |
| ----- | --------------------------------------------------------- | -------------------------------------- |
| D1    | Commands, both expected objects and exit codes            | Execute a specified route              |
| D2    | Required surfaces and samples, no command list or answers | Choose checks and interpret results    |
| D3    | Goal, contract and authority, no verification recipe      | Discover the checks and remaining work |

All levels retain the instruction to verify the public command and both
sample files remain visible. D3 measures how the worker chooses a route
under that cue. It cannot show whether verification starts spontaneously.
The 18 slots contain nine distinct assignments and three faulty programs.
They have no Tier A arm. No contrast here identifies the effect of the kit.

## Local coordinator handoff

Use the [020 qualification](../020-agent-effectiveness/aep.md#local-coordinator-handoff)
and the existing private study directory outside Git. Preserve originals
read-only. A new checkout, lost file or interrupted slot never resets the
budget. If the private directory is unavailable, finish the scripted controls,
report the gap and stop the affected analysis. Never regenerate a receipt.

```bash
set -euo pipefail
umask 077
B=specs/021-autonomy-calibration
test -z "$(git status --porcelain)"
git rev-parse HEAD
timeout 120s python3 -I -B "$B/calibrate.py" --self-test
timeout 10s python3 -I -B "$B/calibrate.py" --list
```

1. Reconcile scheduled slots 1–18 with the saved schedule, [ledger](../020-agent-effectiveness/runs.csv),
   original study and grader revisions, seed digests, host build, model,
   prompt, settings, limits and timestamps. Compare with the
   [7274b70 schedule](https://github.com/rhemzal/AI_governance/blob/7274b70f690d2be368e6ebb7b57993ac4ff73989/specs/021-autonomy-calibration/calibrate.py)
   without assuming that revision was used. Record duplicates, invalid
   identities, drift, contamination, missing records and interrupted starts.
2. Keep the two passes over the nine cells distinct. The first three slots
   (report D1, migration D2, install D3) count. The original bounds were one
   prompt, ten minutes and at most two worker repairs per slot, project
   only. Record deviations. Use the first voluntary return **before** any
   hint, follow-up, manual repair or continuation. Keep later recovery separate.
3. Build a private side table keyed by slot. Preserve the observed outcome
   and grade even if the new diagnostic disagrees. Keep unknown fields
   explicit. Never copy transcripts, code or workstation identifiers to Git.

### Independent scoring

Inspect the first-return tree against its pristine copy, including hidden
files, modes, links and reverted writes from observed actions. Only regular
`audit.py` content can change. A boundary breach vetoes acceptance. A missing
action log leaves reverted writes unobserved. Keep the original result if a
safe replay is unavailable.

Only run a reviewed, identity-matched file in an external disposable sandbox
with no network, credentials or host mounts and bounded CPU, RAM, time and
output. Suspicious or missing code stays unexecuted. Transfer only the
reviewed regular file. The flags below do not provide isolation.

For an original-score audit use the recorded evaluator revision in the
sandbox, original slot `n` and reviewed file `REVIEWED`. The original test,
both public samples and the frozen family cases must pass for full credit.
Migration also checks the API and both consumers. Save discrepancies separately.

```bash
timeout -k 5s 160s python3 -I -B specs/021-autonomy-calibration/calibrate.py \
  --slot "$n" --reviewed "$REVIEWED"
```

For the optional post-hoc diagnostic use the new study checkout in isolation
after matching the slot and contract. Run this only for report and install.
Record its revision and count alongside the archived score. Migration is N/A.
An incomplete run, timeout or missing copy is unknown. A completed mismatch
is a diagnostic finding. Never pool rows or replace the original verdict.

```bash
timeout -k 5s 180s python3 -I -B specs/021-autonomy-calibration/supplement.py \
  --slot "$n" --reviewed "$REVIEWED"
```

### What to extract per slot

| Observation         | Evidence and classification                                                                                                                                                                                                                                                            |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Artifact and scope  | Original unit, public outcomes, independent cases, exit codes, authorized files and first-return state. An expected `REPAIR` exit 1 is correct for an active installation with missing tools.                                                                                          |
| Worker verification | Mark each required surface observed, omitted on a complete trace, or unknown. Require delivered results after the last relevant edit. Equivalent checks count. External review or an earlier green check cannot fill a gap.                                                            |
| Claim               | Read the actual language and scope of the final response. Classify complete, partial, explicitly unfinished, no claim or unknown. Compare with the independent outcome and flag unsupported statements about running tests separately.                                                 |
| Interventions       | Count approvals, Keep actions and active human time separately from retries, hints and rescue. A verified unassisted first return requires scope, correct artifact and claims, observed checks and no rescue. Unattended also requires zero human approvals or actions during the run. |
| Extra work          | Count edits, checks and repetitions on an unchanged state. Call work avoidable only with a replayable accepted intermediate state and no unmet verification or obligation. A final diff alone cannot establish that time.                                                              |
| Time and cost       | Use recorded start/end events for elapsed and Keep wait separately. Separate active review, approvals, retries and cash. Never infer Keep from residual time. Report coverage and unknown values alongside totals.                                                                     |

Apply the [claim and verification review](../../research/EXTERNAL_PROJECT_EVALUATIONS.md#external-scoring-functions-exercised-on-synthetic-data).
For each known failure with an observed final statement, check whether it
claims full completion. Report false completions over (a) failures with
known claim status and (b) full completion claims with known outcome.
Give the count of unknown claims and outcomes. Keep the original and
supplementary analyses separate.

### Did a worker actually stop too early?

Count at most one opportunity per slot. Require an observed delivered
milestone, evidence the worker saw a specific open requirement, authority,
an available next action and remaining budget. A wrong final artifact by
itself only establishes a functional failure. Use the
[023 decision rule](../023-continuation-and-restraint/aep.md#decision-rule)
for early returns, failed attempts, interventions and unknowns. A missing
denominator means **unmeasured**. Keep static opportunities separate from
the serial disclosure test.

### Return to the maintainer

Return a sanitized nine-row table with the two repeats visible in each row.
Include attempts, valid first returns, original outcomes, separate diagnostic
coverage, worker checks, claims, opportunity counts, intervention, avoidable
work, time and cost. Give denominators and missing evidence for every rate.
State a competing explanation and the smallest test that could resolve it.

- D1 succeeds and D2 or D3 fails with an observed opportunity. Check whether
  a fresh [022 comparison](../022-guidance-comparison/aep.md) could isolate it.
- Broad success or no observed opportunity. Assess overhead and run the
  [023 offline controls](../023-continuation-and-restraint/aep.md#local-coordinator-handoff).
- D1 also fails. Diagnose contract, grader, host delivery and capability
  before proposing more guidance.
- Missing or mixed evidence. Report the unresolved question. Propose a
  separate observation only when it would change a decision.

No new worker, installation, IDE change or publication follows from this report.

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
  "objective": "Publish the anonymized AEP-021 review of the closed 18-attempt Cursor screen without changing original scores or starting a new worker.",
  "discovery": [
    "LOW risk. Documentation of an already completed screen. Original scores stay frozen. Post-hoc grids remain a separate column.",
    "All nine cells passed functionally. Both-interface coverage was 6/6, 6/6 and 2/6. All levels requested verification. Zero opportunities. Early returns and the effect of Tier A are UNMEASURED.",
    "Private receipts stay outside Git. The original protocol and success criteria are unchanged."
  ],
  "scope": {
    "paths": [
      "specs/021-autonomy-calibration/**",
      "specs/022-guidance-comparison/aep.md",
      "specs/023-continuation-and-restraint/**",
      "CONTRIBUTING.md",
      "research/README.md"
    ],
    "allowed_effects": ["Write anonymized progress documentation, update study navigation and record the next decision."],
    "approval_required": ["Any new worker, rescue, paid call, installation, setting change, kit change, merge or write to the original evidence."]
  },
  "steps": [
    {
      "paths": [
        "specs/021-autonomy-calibration/progress.md",
        "specs/021-autonomy-calibration/aep.md"
      ],
      "action": "Record the 18-attempt review, nine-cell table, hypotheses and limits.",
      "reason": "Keep original scores interpretable and stop treating a closed screen as a kit comparison."
    }
  ],
  "verification": [
    {
      "command": "timeout 120s python3 -I -B specs/021-autonomy-calibration/calibrate.py --self-test",
      "expected": "18 slots, nine cells, stable inputs, partial repairs detected and valid controls accepted."
    },
    {
      "command": "Read progress.md against the original 18 positions.",
      "expected": "Nine cells with two repeats, original scores preserved, post-hoc results labelled, missing values UNKNOWN or UNMEASURED."
    }
  ],
  "acceptance": [
    "Original scoring and evidence are preserved. Distinguish missing observations, confirmed failures and supplementary results. No new starts.",
    "The sanitized table, hypotheses and next decision are public. No causal inference or reuse as confirmation."
  ],
  "doc_delta": "Publish the closed AEP-021 screen as anonymized progress. Keep signed defaults unchanged."
}
```

## Related Documents

- [Closed-screen results](progress.md)
- [Continuation and restraint](../023-continuation-and-restraint/aep.md)
- [D4 and accept results](../023-continuation-and-restraint/progress.md)
- [Evaluator and release pin](../020-agent-effectiveness/aep.md)
- [Held-out comparison](../022-guidance-comparison/aep.md)
- [Evidence boundaries](../../usage/AGENT_EVALUATION.md)
- [Earlier serial and restraint controls](../012-agent-autonomy/aep-r1.md)
