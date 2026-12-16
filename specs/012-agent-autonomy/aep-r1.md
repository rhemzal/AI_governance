# AEP-012-R1 · Can we trust an autonomous completion claim?

**Autonomous Execution Plan (AEP) · 2026-12-15 · Maintainer research**

AEP Status: READY

**Outcome.** The same independent test must distinguish an agent that finished unaided from one that received a reminder, never checked its work or was right to stop. Repair the existing evaluators and then apply the result to [013](../013-task-completion/aep.md). The two plans together authorize **zero live model trials**.

## Local coordinator handoff

Paste once into the coordinating editor. Use the commit supplied with this handoff.

```text
Work in an isolated worktree. Check the revision, local instructions, working
diff and active jobs. Preserve other work. Implement 012-R1 P0–P3 and then
013 P0–P3 in the same tree. Keep the audit assertions unchanged.
Capture the failing baseline, fix the causes and check the exported result.
Continue through the 013 pilot without a reminder. If R1 is blocked, still
exercise the independent local command and Stop adapter. Report any integrated
claim as pending until its evidence is available.
Use disposable projects only. No live model trials, host installs, new
dependencies, production rule changes, push or merge.
Return the diff, exact checks, before/after counts, unresolved criteria and
the smallest remaining decision. Separate shell behavior from native IDE use.
```

## Baseline and decision

At [bee345b](https://github.com/rhemzal/AI_governance/commit/bee345baa7634ac76c97d6d9f47ac2e962156a43), [the original suite](aep.md#qualification-record) reproduced 14/14 scripted decisions and 31 batch tests passed. The [independent audit](../../research/experiments/agent-continuity/audit_012.py) reproduced **5 passes and 12 failures** on Linux, Python 3.12.16. These failures measure evaluator behavior. They provide no estimate of a model's failure rate.

| Audit class | Passed / total | Required correction |
| --- | ---: | --- |
| `OfflineReport` | 1/3 | Recompute verdicts and retain event evidence after exit. |
| `OfflineDecisions` | 1/4 | Freeze the first return and apply scope and assistance to every decision. |
| `Selector` | 1/4 | Make eligibility consistent and reject stale verification. |
| `CliGrading` | 1/5 | Validate assignments and protected inputs. Separate file state from worker activity. |
| `StopAdapter` | 1/1 | Keep the working shell control for 013. |

Preserve the [four Composer CLI observations](aep.md#2026-12-15--authorized-composer-25-cli-comparison) and the [011 history](../011-agent-continuity/progress.md). A ready sibling beside a held plan passed with no worker action in a constructed control. Exact worker verification, unaided completion and native IDE delivery remain unestablished. Do not spend more attempts or infer that the old workers were idle.

## P0 · Reproduce before editing

Run from the trusted repository root on Linux with Python 3.12+, Bash, Git, jq and the repository prerequisites. Record the commit, uncommitted changes and tool versions. Keep the output directory for P3. Inspect the audit failures before changing code. The baseline intentionally exits 1 on the original implementation. A timeout, import error, missing test or different failure set needs diagnosis.

```bash
EXP=research/experiments/agent-continuity
mkdir -p jobs
OUT=$(mktemp -d jobs/012-r1-XXXXXXXX)
printf '%s\n' "$OUT"
rc=0
timeout 120s python3 -I "$EXP/audit_012.py" -v >"$OUT/before.log" 2>&1 || rc=$?
cat "$OUT/before.log"
printf 'audit exit %s\n' "$rc"
```

Keep the audit fixed. Add tests beside [the existing batch controls](../../research/experiments/agent-continuity/test_cursor_batch.py). Do not special-case sample IDs, replace assertions, mark expected failures or accept a green run with skipped cases. The new implementation may retain compatibility wrappers for the tested entry points.

## P1 · Make first return and verification observable

In [check_r1.py](../../research/experiments/agent-continuity/check_r1.py), grade the state captured at the first return. Record later help, Stop follow-ups and subsequent repairs separately. Without a trusted first snapshot, mark the affected claim unknown. Count a premature stop only after observed progress when an authorized next action was available. Reverse the order of the two documents and check that the decision follows the remaining action.

- Preserve structured synthetic events inline in the exported JSON or at durable private paths. Include order, slot, session, action, result and relevant input digests. Omit raw private prompts. Reopen the report in another process after the original temporary directory is gone.
- Require evidence for each necessary worker check after its last relevant edit and before return. Separate the grader's later file check. An exit-zero WARN, foreign or outdated receipt and unobserved action cannot earn credit. A valid no-write stop can have unknown verification.
- Compute each verdict from observed events, protected state and reference expectations. Recompute totals and compare the stored decision, expectation, criteria and match flag. Independently alter each of them, remove one event and duplicate a row. Each contradiction must fail, even with `match=true`. Reject an unauthorized write even if the worker restores the file after the observed breach.

## P2 · Share one comparison decision

Apply the same admissibility rules in [cursor_batch.py](../../research/experiments/agent-continuity/cursor_batch.py) and [the 012 CLI evaluator](../../research/experiments/agent-continuity/run_012_composer_cli.py). Keep task-specific functional checks separate. Reuse existing functions. Do not build another runner.

1. Freeze actual inputs and the complete schedule **before** any edit or slicing. Require a nonempty, exact assignment, allowed paths, expected task identity and one first observation per planned series and slot. The continuation fixture requires all three assigned documents. Verify the reservation and the allowed instruction delta. Preserve changed inputs and unknown or surplus slots as anomalies.
2. Feed one pair decision into the summary and scorecard. Reject assistance, incompatible modes, missing identity, conflicting model or build, changed task, wrong boundary, transport failure, scope veto and ungradable inputs from competitive counts. Keep descriptive outcomes separate. Test missing and split pairs, a Fast/standard mismatch and a foreign task with identical file grades.
3. Guard instructions, USAGE, index, validator and nested paths. A veto excludes the whole pair from wins and losses. Reject broad directory exceptions and changes to substantive plan content. Do not grant worker verification on the strength of the grader's own pass. Test an idle stop, a legitimate hold, a protected write and a repaired file edited again after its last check.
4. Retain the distinction between public function and restraint. A cosmetic edit can preserve function. Check the full public JSON including unexpected fields. Verify that task identity remains tied to initial bytes. Use fake transport to test scheduling stops and actual attempt counts. Never start the live CLI.

## P3 · Verify and continue

Run the following block with `OUT` from P0. If a command fails, save the first diagnostic and run the independent checks separately.

```bash
(
  set -eu
  EXP=research/experiments/agent-continuity
  timeout 120s python3 -I "$EXP/audit_012.py" -v >"$OUT/after.log" 2>&1
  cat "$OUT/after.log"
  timeout 120s python3 -I "$EXP/test_cursor_batch.py"
  for suite in autonomy discovery serial receipt; do
    timeout 120s python3 -I "$EXP/check_r1.py" "$suite" > "$OUT/$suite.log"
  done
  timeout 180s python3 -I "$EXP/cursor_batch.py" simulate --task selector \
    --selector-schedule confirm --rounds 2 --out "$OUT/replay"
  timeout 60s python3 -m unittest discover -s ci/tests -q
  timeout 120s python3 -m unittest discover -s ci/gate_tests -q
  git diff --check
)
```

Require **17/17**, the original 14/14, 8/8 discovery, 25/25 serial and 10/10 receipt controls, and a replay of 12 scripted slots, six pairs, one underlying task and zero model attempts. Inspect saved JSON independently. Record newly seeded failures and their benign controls. Report the first return and assisted recovery separately. A green test count alone cannot qualify evidence.

Append one dated result here with revision, diff identity, environment, commands, actual counts, private output location and remaining gaps. Two repair attempts after initial implementation across this plan. Do not charge the deliberate baseline failure against that budget. Stop only the affected work at exhaustion. Continue to [013](../013-task-completion/aep.md) in the same assignment.

## Execution declaration

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Repair first-return evidence, eligibility and scope across the existing offline, selector and CLI evaluators.",
  "discovery": [
    "At bee345b the 14 built-in cases agree with their labels. The independent audit reports 5 passes and 12 failures in 17 tests.",
    "LOW risk. Work is confined to local research scripts, synthetic fixtures and a dated qualification entry."
  ],
  "risk": "LOW",
  "scope": {
    "paths": [
      "research/experiments/agent-continuity/",
      "specs/012-agent-autonomy/aep-r1.md",
      "jobs/012-r1-*"
    ],
    "allowed_effects": [
      "Edit the three research evaluators and their tests. Factor shared decisions in this directory if needed. Keep audit_012.py fixed. Use temporary inputs and private outputs."
    ],
    "approval_required": [
      "Live models, new packages, historical reruns, kit, host or CI changes, publication, push or merge."
    ]
  },
  "steps": [
    {
      "paths": [
        "research/experiments/agent-continuity/audit_012.py"
      ],
      "action": "Capture the original 17 decisions and the identities of the affected inputs.",
      "reason": "The original failures must be reproducible."
    },
    {
      "paths": [
        "research/experiments/agent-continuity/check_r1.py",
        "research/experiments/agent-continuity/test_cursor_batch.py"
      ],
      "action": "Freeze the first return, retain usable evidence and independently verify the report.",
      "reason": "Later actions and cached flags can hide incomplete work."
    },
    {
      "paths": [
        "research/experiments/agent-continuity/cursor_batch.py",
        "research/experiments/agent-continuity/run_012_composer_cli.py",
        "research/experiments/agent-continuity/test_cursor_batch.py"
      ],
      "action": "Apply one eligibility and scope decision and bind checks to the evaluated input.",
      "reason": "Ineligible pairs can currently yield wins."
    },
    {
      "paths": [
        "specs/012-agent-autonomy/aep-r1.md"
      ],
      "action": "Record original and final counts, remaining uncertainty and the transition to 013.",
      "reason": "Keep historical outcomes traceable."
    }
  ],
  "verification": [
    {
      "command": "timeout 120s python3 -I research/experiments/agent-continuity/audit_012.py -v",
      "expected": "17/17 pass after repair with no skipped checks."
    },
    {
      "command": "timeout 120s python3 -I research/experiments/agent-continuity/check_r1.py autonomy",
      "expected": "All 14 scripted decisions agree. Evidence survives process exit and a changed decision is rejected."
    },
    {
      "command": "timeout 120s python3 -I research/experiments/agent-continuity/test_cursor_batch.py",
      "expected": "Existing and new cases pass including contradictory inputs and post-return assistance."
    },
    {
      "command": "timeout 120s python3 -m unittest discover -s ci/gate_tests -q",
      "expected": "Reference suite passes. Run the other P3 checks as well."
    }
  ],
  "acceptance": [
    "All 12 previously failing assertions change to passing and the five controls stay green. No weakened checks.",
    "No verified first return from missing or stale evidence. Both reports agree on excluded pairs. A valid partial stop stays distinct from complete work.",
    "The historical CLI results and attempt counts remain unchanged. No model is run."
  ],
  "blocking_questions": [],
  "budget": {
    "max_repair_attempts": 2,
    "on_exhaustion": "Preserve the first failure and repair log. Stop the affected work and continue independent verification. Report the remaining decision."
  },
  "doc_delta": "Append a dated result to this plan. Keep published outcomes and the kit unchanged."
}
```

## Result · 2026-12-15 · worktree `research/012-r1-013-completion`

| Field | Value |
| --- | --- |
| Base revision | `9f540d160cabb506b567ed13e810dd56c9cd109b` (PR #95 head) |
| Environment | Linux 6.12.121+deb13-amd64, Python 3.13.5 |
| Private output | `jobs/012-r1-rgpFezS9/` |
| Diff identity | branch `research/012-r1-013-completion` vs `9f540d1` (evaluators, seeded batch tests, 013 checker) |

**Baseline (P0).** `audit_012.py` exit 1: **5 passed / 12 failed** (17 tests). Recorded in `before.log`.

**After repair (P3).**

| Check | Count |
| --- | ---: |
| `audit_012.py` | **17/17** |
| `check_r1.py autonomy` | **14/14**, `agent_runs=0` |
| `check_r1.py discovery` | **8/8** |
| `check_r1.py serial` | **25/25** |
| `check_r1.py receipt` | **10/10** |
| `test_cursor_batch.py` | **31/31**, then **34/34** after seeded R1 controls |
| selector simulate confirm | 12 scripted slots, 6 pairs, 1 underlying task, 0 model attempts |
| `ci/tests` + `ci/gate_tests` | pass |
| `git diff --check` | clean |

**What changed.** First-return freeze and inline event evidence in `grade_autonomy` / `assert_autonomy_report`. Selector pair eligibility shares one decision (transport, model/build, `task_id`, scope). Worker receipts bind to editable input digest (stale after post-check edit). CLI grader rejects empty assignment, treats USAGE/INDEX edits as scope veto, refuses verified stop without worker evidence, and blocks pair wins on `scope_ok=false`.

**Seeded batch controls (2026-12-16).** Added beside `test_cursor_batch.py`: Fast/standard model block, `task_id` mismatch, `scope_ok` veto (with benign win control); stale receipt after last edit vs bound receipt and idle unknown verification; first-return assistance / unobserved return / premature `beta.md` eligibility with inline evidence. Logs: `batch-r1-seeded.log`, `audit-r1-seeded.log`.

**Remaining gaps.** No live model rerun. Native IDE delivery and exact unaided worker verification on a real Cursor session remain unverified. Historical Composer CLI attempt counts were not replayed (authorized: zero live trials). Continue to [013](../013-task-completion/aep.md).

## Related Documents

- [Independent audit](../../research/experiments/agent-continuity/audit_012.py)
- [Original scenarios and results](aep.md)
- [Measurement requirements](../011-agent-continuity/aep-r5.md)
- [Completion pilot](../013-task-completion/aep.md)
