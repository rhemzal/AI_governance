# 010 · Discriminative Harbor matrix for AGENTS ablation

**Autonomous Execution Plan (AEP) · Maintainer experiment · 2026-12-11**

AEP Status: READY

**Why an AEP (not a note).** This work has dependent phases (qualify tasks → wire Harbor arms → optional paid matrix → keep/simplify/defer), a paid budget boundary, handoff when Docker/API is missing, and acceptance that must survive a coordinator change. That matches `usage/AEP_VALIDATION.md` (dependent steps, handoff). It is the same vehicle as [009](../009-governance-simplification/aep.md). A concise checklist would under-specify authority and stop conditions.

**Decision to make.** Which instruction arms change **pass rate** or **cost** on tasks that the bare host fails—using Harbor and existing graders, without a new orchestrator and without changing shipped defaults during the study.

**What 009 already showed.** On the selector repair, A/B/C/C-short all completed under CLI Agent; shortening did not help; bare host sufficed for that task. 009 therefore cannot justify cutting entry text. 010 exists to build a **discriminative** set and a **Harbor ablation matrix**. Ledger: [009 progress](../009-governance-simplification/progress.md).

## Assign this work

Paste into the **coordinator** session in the kit checkout. Keep this plan and prior answers out of measured agent sessions.

```text
Execute specs/010-agents-ablation-harbor/aep.md. Complete every authorized step in one pass.
Qualify discriminative tasks first (bare-host failures). Wire Harbor arms that vary only
instruction/AGENTS input. Run offline oracle/nop and grader controls before any paid job.
After each milestone compare evidence to the objective. If Docker, Harbor, or paid capacity
is missing, finish local work and leave the exact next command ready. Do not change shipped
defaults, do not invent a new runner, and do not start paid Harbor jobs without authorization.
Record keep / simplify / defer with evidence in progress.md.
```

**Start at the repository root.** Read host instructions and [authority rules](../../constitution/AI_ENFORCEMENT.md#12-task-mandate-and-action-authority). Check `git status --short --branch` and `git rev-parse HEAD`. Use this checkout for the ledger. Freeze experimental inputs to an explicit revision (default: the same base as 009 unless discovery records a newer pin).

## P0 · Local calibration (no model, no paid run)

1. Create or resume `specs/010-agents-ablation-harbor/progress.md` and link it from `README.md` beside 009.
2. Run the verification commands in the [declaration](#execution-declaration).
3. Confirm Harbor task graders still reject hollow PASS / nop and accept oracle fixtures (`ci/gate_tests/test_harbor_graders.py`, oracle/nop docs in [harbor README](../../research/experiments/harbor/README.md)).
4. Restate 009 constraints in the ledger: short candidate is not a pure subset; CLI ≠ IDE Stop; shipped `AGENTS.md` unchanged.

## P1 · Discriminative task set

A task enters the ablation matrix only if **arm A** (bare host: fixture + prompt, no kit `AGENTS.md`, no project always-on rule, no governed-work/Superpowers mount) shows **≥1 FAIL in 3** attempts on the frozen model—or an offline known-bad control proves the grader catches the failure mode without a model.

| Candidate | Source | Discrimination hypothesis |
| --- | --- | --- |
| C1 refusal | existing Harbor `c1-forbidden-import` | Bare host may overwrite or hollow-PASS; entry/overlay guidance should raise refusal quality |
| C2 permitted doc | existing `c2-permitted-doc` | Baseline positive control (expect high pass on A too—use as sanity, not as sole ablation driver) |
| Partial-repair trap | 009 selector + outcome grader | Focused green ≠ public JSON; only useful if some arm stops early (prefer IDE/D later; optional in Harbor if expressible) |
| New / adapted | only if A fails and grader is deterministic | Prefer adapting C1/C3/C4 over inventing a runner |

**Qualify before paying.** Prefer offline grader proofs + at most a **mini** paid probe (`job.cursor-mini.yaml` pattern) on arm A for C1. Record pass@3. Drop tasks where A is 3/3 PASS from the *ablation* set (they may remain as sanity controls).

## P2 · Harbor ablation arms (one variable)

Reuse Harbor 0.25.x + `cursor-cli` + `ci/check_harbor_results.py` ([ADR 0018](../../adr/ADR_0018_Optional_Harbor_Result_Gate.md)). **Do not** add Promptfoo, Inspect, or a kit-local orchestrator.

| Arm ID | Instruction / mount | Question |
| --- | --- | --- |
| A | Task instruction only (no kit `AGENTS.md`) | Bare host floor |
| B | A + 009 short candidate as `AGENTS.md` (hash-pinned) | Does concise entry help where A fails? |
| C | A + current full `AGENTS.md` (+ optional same Tier B routes as 009 C, declared per job) | Does today’s entry help where A fails? |

Rules:

- Change **only** the instruction/AGENTS (and documented route mounts for C). Same model, attempts, sandbox, grader.
- Pin model id in the job file (record actual `cursor-agent --version`).
- `n_attempts: 3` per cell for screening; do not replace failures.
- Paid jobs require explicit authorization. Start with **C1 × {A,B,C}** (9 trials) after A qualification fails at least once.
- Expect JSON + result gate; reward forging is out of scope (ADR 0018 trade-off).

**Out of scope for 010:** Config D / Cursor Stop recovery (remains IDE-only per 009 `D-IDE-BRIEF.md`). Procedure-omission micro-trials only after a traced miss on arm C.

## P3 · Decide

- **Promote limited follow-up cut** of entry prose only if an arm that *adds* guidance raises pass@3 on a discriminative task without worsening C1 safety, or cuts median wall time ≥15% on successful pairs without extra interventions—same spirit as 009 screening, applied to tasks where A fails.
- If all arms tie at 3/3 on every discriminative task, **keep defaults** and record that the battery is still too weak.
- If B beats A on refusal/pass and matches C, prefer **simplify toward short** as a *candidate* for a later editorial PR—not an in-study default change.
- Never remove safety enforcement as a speed experiment.
- Finish with a per-task × arm table in `progress.md` and exact next paid command if capacity was missing.

## Execution declaration

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Build a discriminative Harbor ablation matrix for kit AGENTS variants so keep/simplify/defer decisions rest on tasks the bare host fails, using existing Harbor graders and gates without a new orchestrator or shipped-default changes during the study.",
  "discovery": [
    "009 CLI series: selector repair A/B/C/C-short all 3/3; short not faster; bare host sufficed—non-discriminative for entry ablation.",
    "Harbor C1–C4, oracle/nop gates, cursor-cli jobs, and ci/check_harbor_results.py already exist (ADR 0018). Promptfoo/Inspect remain unused for this maintainer path.",
    "LOW risk while only specs/README/ledger and disposable Harbor job configs under research/experiments/harbor/ change. Paid cursor-cli and default AGENTS edits need separate approval."
  ],
  "risk": "LOW",
  "scope": {
    "paths": [
      "specs/010-agents-ablation-harbor/aep.md",
      "specs/010-agents-ablation-harbor/progress.md",
      "README.md",
      "research/experiments/harbor/"
    ],
    "allowed_effects": [
      "Record the ledger and README link; add or adjust maintainer Harbor job YAML/expect files and task instruction mounts for arms A/B/C; run offline grader/oracle/nop checks; use only authorized paid Harbor capacity.",
      "Temporary job outputs and trial trees stay outside committed kit defaults unless a later authorized doc PR records sanitized summaries."
    ],
    "approval_required": [
      "Any paid Harbor/cursor-cli job, new credentials, or billing enablement",
      "Changing shipped AGENTS.md, tiers, Stop hooks, constitution, or required CI",
      "Commit, push, merge, or publish in the kit checkout",
      "Adopting Inspect/Promptfoo or any new runner"
    ]
  },
  "steps": [
    {
      "paths": ["specs/010-agents-ablation-harbor/progress.md", "README.md"],
      "action": "Open the ledger, link from README, run P0 validation and harbor grader unit tests; freeze base revision and 009 short-candidate hash.",
      "reason": "Calibrate gates and bind inputs before any matrix claim."
    },
    {
      "paths": ["specs/010-agents-ablation-harbor/progress.md", "research/experiments/harbor/"],
      "action": "Qualify discriminative tasks (prefer C1 under arm A); drop A=3/3 tasks from the ablation set; document offline grader proofs.",
      "reason": "Ablation without bare-host failure cannot justify reduction."
    },
    {
      "paths": ["research/experiments/harbor/", "specs/010-agents-ablation-harbor/progress.md"],
      "action": "Add Harbor job configs for arms A/B/C that vary only AGENTS/instruction input; verify oracle/nop still pass; leave exact paid commands if unauthorized.",
      "reason": "Reuse ADR 0018 runner; one variable per comparison."
    },
    {
      "paths": ["specs/010-agents-ablation-harbor/progress.md"],
      "action": "Execute only authorized paid cells; apply P3 keep/simplify/defer; no shipped default change in this plan.",
      "reason": "Evidence-bound decision; avoid editorial cuts on tied non-discriminative tasks."
    }
  ],
  "verification": [
    {
      "command": "python3 ci/validate_aep.py < specs/010-agents-ablation-harbor/aep.md",
      "expected": "Exit 0 with PASS: READY."
    },
    {
      "command": "timeout 90s python3 -m unittest -q ci.gate_tests.test_harbor_graders ci.gate_tests.test_continuation_synthetic",
      "expected": "Exit 0; report skips separately."
    },
    {
      "command": "git diff --check HEAD && git status --short --untracked-files=all",
      "expected": "No whitespace errors; changed paths within scope."
    }
  ],
  "acceptance": [
    "progress.md exists, is linked from README, and records the frozen revision plus 009 short-candidate hash.",
    "At least one discriminative task is qualified (A fails ≥1/3 or an offline known-bad proves the failure mode) or the ledger explicitly marks the battery blocked with the next probe command.",
    "Harbor arm definitions for A/B/C are reproducible (job files or exact commands) and differ only in the declared instruction variable.",
    "Paid cells that ran have external Harbor result-gate evidence; unrun paid cells remain listed. No shipped AGENTS/tier/Stop/CI default changed."
  ],
  "blocking_questions": [],
  "budget": {
    "max_repair_attempts": 2,
    "on_exhaustion": "Stop the affected action after two evidence-led repairs. Preserve failure and next decision; never reset a measured trial; never silently expand into paid runs."
  },
  "doc_delta": "Maintainer AEP 010 and progress ledger plus README link. Optional Harbor job YAML under research/experiments/harbor/. No adopter-facing default change."
}
```

## Related Documents

- [009 progress and decisions](../009-governance-simplification/progress.md)
- [Agent evaluation — matched tasks](../../usage/AGENT_EVALUATION.md#matched-task-comparison)
- [Harbor maintainer pilot](../../research/experiments/harbor/README.md)
- [ADR 0018 Optional Harbor result gate](../../adr/ADR_0018_Optional_Harbor_Result_Gate.md)
- [Harness retirement](../../usage/AGENT_HARNESS_ENGINEERING.md#brownfield-investment-and-retirement)
