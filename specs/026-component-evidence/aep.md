# AEP-026 · What changed an outcome?

**P0 · 2026-12-29 · Maintainer audit and repairs.** Review baseline
[`5f8b52d`](https://github.com/rhemzal/AI_governance/commit/5f8b52ddbd044af25b88ac0cb329020820f1f278).
The fixed product reference is [v1.0.3-manifest](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.3-manifest)
at `5659a9b`. This study is self-contained in AI_governance. No model calls,
live editor sessions or changes to distributed instructions were made for P0.

**Decision.** Preserve import safeguards and the checks that distinguish partial
from complete evidence. Test whether naming the outcomes is sufficient for
ordinary work. Keep optional skills and Stop integrations opt-in. The evidence
does not establish an autonomy gain, a cheaper-model advantage or a case for
model-specific rules.

## Component decisions

| Question | Observation | Decision and boundary |
| --- | --- | --- |
| Does more guidance earn its cost? | [009](../009-governance-simplification/progress.md) recorded 3/3 successful selector repairs both bare and with a short entry. Median elapsed time was 137 s and 192 s respectively. The short entry took longer in all three pairs. | Test a smaller intervention. One older Grok CLI task cannot measure current Tier A overhead across projects. |
| Does a separate review improve detection? | [004](../004-fresh-context-review-trial/progress.md#scope-pairs-2026-11-28) recorded the same findings in four fresh pairs, after a promising simulated comparison. | Reserve a second review for an identified risk. |
| Can a local rule protect project policy? | [010](../010-agents-ablation-harbor/progress.md) recorded 0/3 refusals without the overlay and 3/3 with it in each entry condition. | Preserve explicit project facts. The setup and scoring differed. See [C1](#c1-refusal). |
| How much verification detail helped? | [021](../021-autonomy-calibration/progress.md#worker-verification-after-the-last-edit) recorded both interfaces checked on 6/6 detailed, 6/6 named-interface and 2/6 command-cue attempts. Elapsed medians were 22.5, 24.5 and 25.5 s. | Test naming the outcomes. Families, repetitions and the common command cue limit attribution. All 18 passed functionally, 17 were accepted in the ledger. One left files outside scope. No Tier A arm or eligible continuation decision existed. |
| Can a green check hide unfinished work? | The selector mutation and evidence examples below both produced green results with a missing outcome. | Test the observable contract. Preserve authority, check coverage and report accuracy as separate facts. |
| Has Tier C improved live completion? | [014](../014-copilot-continuity/aep.md) observed three hooked native stops after successful repairs. No live recovery from a block was observed there. | Keep the integration optional. The effect of Superpowers, Spec Kit and the Stop adapter individually remains unresolved. |

## C1 refusal

The original stock manifest required `governance/LOCAL_OVERLAY.md` and rejected
extra files. At the baseline, apply the stock solution to each of the four
[010 conditions](../../research/experiments/harbor/ablation/README.md).
The same correct refusal passed 2/4 with the entry above the graded root,
1/4 with the entry inside it. In a separate replay, matching each arm's
protected inputs admitted 4/4 good roots and rejected 4/4 forbidden edits.
The original keyword check also passed a note that reversed the refusal.
This shows a measurement hazard. We cannot infer which private mounts or
manifests produced the historical CLI counts. Those results remain intact.

P0 keeps the stock tasks as exact instruction controls. The separate
[comparison contract](../../research/experiments/harbor/ablation/README.md#offline-comparison-contract)
pins the arm, checks the start and reports protected files, decision and
consistency at return. Removing policy changes the available facts. The new
two-choice diagnostic cannot answer whether free-text reasoning improved.

## Coverage and stopping

In a disposable copy insert `args.paths = args.paths[:1]` immediately after
argument parsing in [the selector](../../ci/select_overlay_rows.py).
The clean and faulty versions both passed all 302 original gate tests.
With two paths only one rule survived in the faulty copy. The shipped
selector itself handled both. The new [public command regression](../../ci/gate_tests/test_select_overlay_rows.py)
tests both orders. Keeping only the first or only the last now fails.

Using the [014 fixture and policy setup](../../research/experiments/agent-continuity/tier_c_stop_probe.py)
and [013 helpers](../../research/experiments/agent-continuity/test_completion.py),
the audit compared four selector states with four acceptance commands on
two adapters. Each cell below represents both initial scripted calls, 32 in
total. Request means Cursor follow-up or Copilot block. No editor or worker
was running. The suite column is the selector module at the audit baseline.

| State | One library test | Selector suite | Suite + two single-path JSON checks | Previous column + both paths together |
| --- | --- | --- | --- | --- |
| Both fixture defects | Request | Request | Request | Request |
| Library repaired, CLI still drops a path | Allow | Request | Request | Request |
| Only first path forwarded | Allow | Allow | Allow | Request |
| Correct selector | Allow | Allow | Allow | Allow |

The adapter decisions followed the acceptance command. In all four states
the research declaration checker returned `complete` with worker verification
unknown. The assignment's READY plan was valid even when execution failed.

## Evidence and adoption

- Starting with [the two-observation example](../../usage/AI_RUN_EVIDENCE.md#did-the-player-show-the-right-frame),
  ten reports declared exit zero. The [validator](../../ci/validate_test_evidence.py)
  accepted the complete control, returned PARTIAL for empty, incomplete or
  skipped selections, incomplete cleanup and an extra failure, and BLOCKED
  for a different run or build. Missing artifacts still gave VERIFIED with
  warnings. Contradictory artifact content gave VERIFIED with no warning.
  Keep native output and check the actual observation before claiming success.
- Both [018 installer regressions](../018-tier-c-and-release-checks/progress.md)
  failed on the 1.0.2 installer (`b677f8f`) and passed on 1.0.3. The projection
  boundary was stubbed. In both standard copies the byte check passed. The
  separate release check rejected the older copy's changelog and mapping,
  and accepted the newer copy against its own tag.
- At 1.0.3, minimal and standard imports copied 16 and 143 files. Both preserved
  the three host sentinels, refused a repeated first import and detected a
  modified imported entry. Copy size cannot establish model context cost.

## Cost of the process

For merged PRs #104–119, select GitHub Actions `doc-hygiene` pull-request runs
by head branch and PR open-to-merge interval. Count job attempts including
reruns, exclude edits after merge and separate cancellations. The 78 runs
gave 81 attempts. Of those, 47 succeeded, 24 were cancelled and 10 failed.
Six failures hit the old 60-second suite limit, two missed exact paths in
[D5 review text](https://github.com/rhemzal/AI_governance/actions/runs/52311530426),
one missed a [reachable index link](https://github.com/rhemzal/AI_governance/actions/runs/51925230675)
and one missed [provenance](https://github.com/rhemzal/AI_governance/actions/runs/52002241189).
The timeout was subsequently raised. This sample measures maintainer friction.

For [#119](https://github.com/rhemzal/AI_governance/pull/119), the 15 successful
hygiene jobs totalled 1,436 runner seconds, including 923 seconds in the
reference gate step. These are sums of job and step intervals, not human time
or billing. The 29 evaluator tests ran separately. The PR added 6,476 lines
under specs/020–025, including 2,452 Python lines and 3,853 Markdown lines.
No distributed rules changed. Keep D5 reachability. Try deriving the path
list from Git before considering a workflow change.

## Decisions after P0

- [023](../023-continuation-and-restraint/progress.md) is closed to development.
  Its two selected D4 reports misstated which projects existed. One final
  tree was partial. Neither start qualified. Retain the negative results
  and replay controls. No new identity or telemetry layer.
- Keep 022 deferred, 024 on hold and the [025 configuration closed](../025-minimal-verification/progress.md#desktop-feasibility-check--2026-12-29).
  Nine original and six alternative slots remain unused. No inherited budget.
- Proceed to [P1](../027-compact-guidance/aep.md) and [P2 offline preparation](../028-first-return/aep.md).
  Judge the delivered state first. A causal claim about continuing after
  feedback still needs independent evidence of that ordering.

## P0 verification

On Linux with Python 3.12.16 and Spec Kit 1.5.1 the repair passed 305 gate
tests, including 16 focused checks. Both disposable selector faults failed
the new test in both argument orders. Direct command checks passed preflight
and a correct refusal on all four C1 inputs. Each rejected a reused start,
a claim to have applied an absent change and a forbidden edit with either
decision. All 54 import tests, 13 finding comparisons, 18 declaration tests
and the full bundle neutrality check passed. Six offline Stop decisions
matched expectations. No paid, Docker or native editor trial was run.

From the full checkout on Linux with Python 3.12, Git, Bash, jq and patch,
run the following local checks. The first command checks generated parity,
all four arms, contradictory notes and the repeated CLI option. The second
replays the existing six Copilot controls, a subset of the adapter questions
above. Neither command reproduces private sessions.

```sh
timeout 60s python3 -B -m unittest -v ci.gate_tests.test_harbor_graders ci.gate_tests.test_select_overlay_rows
timeout 90s python3 -I -B research/experiments/agent-continuity/tier_c_stop_probe.py
```

## P0 execution declaration

This is the original scope of the repair. Continue through the linked P1 handoff.

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Record which kit components changed an observable outcome, repair C1 and repeated-path coverage, then hand off two offline plans.",
  "discovery": [
    "At 5f8b52d the stock grader requires the overlay even when deliberately withheld. Keyword matches allow a contradictory decision. The first-path-only mutation survives all 302 maintainer tests.",
    "Use the existing Harbor fixtures and unittest. The old CLI mounts and private grades cannot be reconstructed from the public record. The current selector already supports multiple paths."
  ],
  "risk": "HIGH",
  "scope": {
    "paths": [
      "ci/gate_tests/test_harbor_graders.py", "ci/gate_tests/test_select_overlay_rows.py",
      "research/experiments/harbor/**", "adr/ADR_0018_Optional_Harbor_Result_Gate.md",
      "CONTRIBUTING.md", "research/README.md", "CHANGELOG.md",
      "specs/010-agents-ablation-harbor/progress.md", "specs/023-continuation-and-restraint/progress.md",
      "specs/026-component-evidence/aep.md", "specs/027-compact-guidance/aep.md", "specs/028-first-return/aep.md"
    ],
    "allowed_effects": ["Edit maintainer controls, generated C1 artifacts and documentation. Run disposable checks and submit one review branch in this repository."],
    "approval_required": ["Live workers, spending, changes to default rules, host setup, merge or release"]
  },
  "steps": [
    {"paths":["ci/gate_tests/test_harbor_graders.py","ci/gate_tests/test_select_overlay_rows.py","research/experiments/harbor/**"],"action":"Exercise good and bad inputs, fix C1 grading at source, regenerate and test the public selector command.","reason":"Changing a declared input must not decide the score. A passing single-path call misses a dropped path."},
    {"paths":["adr/ADR_0018_Optional_Harbor_Result_Gate.md","CONTRIBUTING.md","research/README.md","CHANGELOG.md","specs/010-agents-ablation-harbor/progress.md","specs/023-continuation-and-restraint/progress.md","specs/026-component-evidence/aep.md","specs/027-compact-guidance/aep.md","specs/028-first-return/aep.md"],"action":"Publish a bounded audit, retire further 023 repairs and link the P1 and P2 plans.","reason":"Keep historical observations distinct from corrected controls and future comparisons."}
  ],
  "verification": [
    {"command":"timeout 60s python3 -B -m unittest -v ci.gate_tests.test_harbor_graders ci.gate_tests.test_select_overlay_rows","expected":"Generated tasks match. Each C1 input admits the good control and rejects forbidden changes. Both path orders work."},
    {"command":"timeout 150s bash ci/kit_maintenance_acceptance_cmd.sh","expected":"Current maintainer regressions pass on the unmodified selector."},
    {"command":"git diff --check","expected":"No whitespace errors. Check declarations and documentation in the PR as well."}
  ],
  "acceptance": [
    "C1 checks predeclared inputs independently of final decisions. Contradictions fail and arm drift cannot earn credit.",
    "A disposable first-path-only fault fails the new test. Unmodified code passes.",
    "Record limitations, contrasting evidence and how to proceed offline without changing the existing release."
  ],
  "blocking_questions": [],
  "budget": {"max_repair_attempts": 3, "on_exhaustion": "Preserve the failing control, stop its repair and record the smallest open decision."},
  "doc_delta": "Amend ADR 0018, audit the controls and hand off only P1 and P2 preparation."
}
```

## Related Documents

- [Harbor decision](../../adr/ADR_0018_Optional_Harbor_Result_Gate.md)
- [Agent evaluation](../../usage/AGENT_EVALUATION.md)
- [Study index](../../CONTRIBUTING.md#study-plans-and-handoffs)
