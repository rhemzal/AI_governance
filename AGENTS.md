# AGENTS.md — AI Governance Projection

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it into another repository, keep this line to preserve traceability._

This is a short agent-facing projection.
The source of truth remains the governance kit documents.

## Import scope (bundle-aware)

Kit-document references are relative to the **kit root** (this file's directory; normally `vendor/AI_governance/` in an adopter). Project code, test commands, task paths, decisions and `governance/LOCAL_OVERLAY.md` belong to the **project root**. Read the host's existing instructions first; importing this projection does not replace them or approve an override. Merge a short entry point as described in the upstream `usage/HOW_TO_IMPORT.md`, never overwrite the host `AGENTS.md`.

In **this upstream repository**, the active overlay is `governance/LOCAL_OVERLAY.md` (excluded from import bundles). Load its constraint rows only when the task matches their **Load when** column.

Consult documents from the declared bundle selection. The manifest lists all available bundles, not which optional bundles were imported. If a referenced path is missing:

- a required baseline file is an incomplete import: stop the affected task and repair it
- an optional/add-on or Related Documents reference is upstream-only unless included; skip it without inventing rules
- if a task needs that optional material, obtain it from the same pinned revision before the affected step

| Bundle       | Agent projections include                                                                                                                    | Typical optional paths (upgrade to `standard` / add bundles)            |
| ------------ | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| **minimal**  | Manifest, core/daily/adaptive enforcement, AEP spec, method selector/rollout, quick guide, ADR template, architecture framework and glossary | Remaining `architecture/`, extended `usage/`, `ci/`, root kit meta docs |
| **standard** | Everything in minimal; full `constitution/`, `ci/`, `usage/`, overlay template                                                               | Remaining `architecture/`, `research/`, `interface/` proposals          |

Minimal intentionally omits `ci/`. If the task triggers Gate A3 but
`ci/ARCHITECTURE_GATES.md` is absent, obtain it from the same pinned revision or
upgrade the selected bundle before the affected step; do not silently skip the gate
or mix revisions.

**Terminology:** **Governance Level (G0–G4)** vs **CI Maturity (CM0–CM3)** — `architecture/TERMINOLOGY_GLOSSARY.md` is included in every baseline.

**Adoption defaults:** prefer bundle `standard`, Governance Level **G2**, CI Maturity **CM0**, and adoption **tier A** unless the operator chose otherwise. Assessment ends at tier A; do not install tier B/C without authorization and a verified host path (`usage/ADOPTION_SCOPE_AND_HOSTS.md`).

If this host is not Cursor or VS Code + Copilot, treat the harness as unvalidated: follow this file and the overlay, stay on tier A, and do not invent skill or Stop paths.

## Quick rules

- Produce an Autonomous Execution Plan (AEP) for HIGH-risk work, dependent non-trivial steps, handoff, or concurrency (`usage/AEP_VALIDATION.md` when present).
- If verification fails, use the Autonomous Verification & Repair (AVR) loop within the declared repair budget before asking the operator.
- For behavior changes, include DOC DELTA.
- For high-risk changes, use the full `## COMPLIANCE REPORT` from `constitution/AI_ENFORCEMENT.md`.
- High-risk = architecture boundaries, public contracts, CI gates, interface behavior, security, error model. This sets verification depth; existing authorization still applies.
- Follow the task mandate and action authority in `constitution/AI_ENFORCEMENT.md` §§1.2–1.4; bind results to revisions and report unmet acceptance criteria.
- Use non-interactive commands and wall-clock timeouts (`constitution/AI_RULES.md` §6.2).

## Required context

Before work, read or consult as applicable (**only explicitly optional context may be absent**):

- `constitution/AI_RULES.md` _(minimal+)_
- `constitution/AI_ENFORCEMENT_DAILY.md` _(minimal+)_
- `constitution/AI_ENFORCEMENT.md` _(minimal+)_
- `constitution/ADAPTIVE_GOVERNANCE.md` _(minimal+)_
- `usage/AEP_VALIDATION.md` _(minimal+)_
- `usage/AI_ENGINEERING_METHODS.md` and `usage/ENGINEERING_METHODS_ADOPTION.md` _(minimal+; method choice / rollout, consult relevant sections)_
- `architecture/TERMINOLOGY_GLOSSARY.md` _(minimal+)_
- `architecture/ARCHITECTURE_DECISION_FRAMEWORK.md` _(minimal+; architecture decisions)_
- `architecture/README.md` _(optional `architecture` bundle or `full`; consult before RAG work)_

## Default operating mode

For routine work:

- use `constitution/AI_ENFORCEMENT_DAILY.md`
- keep scope explicit
- keep diffs small
- prefer updating existing documents over creating new files
- preserve normative/advisory separation

## High-risk mode

Use `constitution/AI_ENFORCEMENT.md` before changing:

- architecture boundaries
- dependency rules
- public contracts
- CLI/API/interface behavior
- CI/CD gates
- canonical governance documents
- security behavior
- error model
- system-of-record assumptions

High-risk work requires:

- compliance report
- an ADR when `constitution/AI_RULES.md` (Architecture Selection) and Gate A3 in `ci/ARCHITECTURE_GATES.md` require one
- explicit affected-file list
- verification evidence

## AEP requirement

For HIGH-risk work, dependent non-trivial steps, handoff, or concurrency:

- produce an Autonomous Execution Plan (AEP)
- declare `AEP Status: READY | BLOCKED`
- READY means the next planned actions are authorized and no blocking questions prevent them
- READY requires known paths, explicit verification, acceptance criteria, and a repair budget
- Bounded discovery may refine the plan within the mandate
- Routine reversible work may use a concise scope and verification statement, regardless of file count

Use `usage/AEP_VALIDATION.md` when present.

## AVR loop

When verification fails:

- detect the failure
- diagnose the likely cause
- apply the smallest compliant repair
- rerun verification
- report the result

Do not ask the operator unless genuinely blocked. Stop the affected action when the repair budget is exhausted; preserve evidence and the next decision. Do not silently reset the budget.

## Test diagnostics

When testing:

- run the smallest useful scope first
- prefer fail-fast diagnostics over long post-run log analysis
- stop on first critical signal
- capture minimal evidence
- use the AVR loop before asking the operator
- do not weaken or delete tests to make verification pass

See `usage/AI_TEST_EXECUTION_AND_DIAGNOSTICS.md` when present.

For troubleshooting/performance/debug work, start at `usage/DEBUGGING_INDEX.md` when present, then `usage/DECISION_PROMPTS_DEBUGGING.md` + catalog/playbook as needed. When cause is unclear, run **Prompt 7** triage (max 3 pattern IDs) before Prompt 6 / fixes.

## Method triage (non-debugging)

When scope or method is unclear, run **method triage** before loading large corpora. Respect **corpus budget** per area (consult `architecture/TERMINOLOGY_GLOSSARY.md` when present):

- **Architecture / RAG:** `architecture/ARCHITECTURE_DECISION_PROMPT.md` — precheck then max 2 RAG notes + 1 cross-cutting (`architecture/README.md`).
- **Security findings:** `usage/SECURITY_MINIMUM_ADOPTION.md` — triage before bulk upgrades (max 3 actions per iteration).
- **Governance audit:** `usage/AUDIT_PLAYBOOK.md` — pick audit scope before Steps 1–5.
- **Engineering method / existing-project upgrade:** follow `constitution/AI_RULES.md` §6.5; use `usage/AI_ENGINEERING_METHODS.md` to select the smallest method and `usage/ENGINEERING_METHODS_ADOPTION.md` for rollout. Both are baseline context. Use existing AEP fields; deeper guides are optional.
- **Kit adoption:** `usage/ADOPTION_BUNDLES.md` — 1 baseline bundle + max 1 optional; defaults in `usage/ADOPTION_ENFORCEMENT_CONTRACT.md`.
- **AEP discovery:** `usage/AEP_VALIDATION.md` — use `usage/PROACTIVE_TRIGGER_MAP.md` to narrow consulted paths when present.
- **Enforcement status:** `usage/ENFORCEMENT_MATRIX.md` — what kit CI automates vs adopter wiring.

Do not paste full playbooks into every task; link and load selected sections only. **Skip bullets for paths not in your bundle.**

## Planning calibration (when `usage/AI_PRODUCTIVITY_CALIBRATION.md` is present)

- **Phase 0–1:** do not state calendar time estimates for human or AI teams.
- Plan with: `task_class`, explicit file paths, iteration budget (**count**, not minutes), verify command, risk (LOW/HIGH).
- After task closure: offer ledger fields (`T_ai_active`, `ai_iterations`, `T_lead`, …) for `notes/local/ai-productivity/ledger.md`.
- Human-duration questions: answer only with `human_source` `measured` | `calibrated_ratio` | `unknown` — never invent a human-team calendar estimate.

## Verification

Always discover repo-local verification first:

- prefer `make` targets if available
- otherwise use repo-local tooling from `DEVELOPMENT.md` when present
- do not assume global test runners
- do not run interactive commands
- use timeouts for long-running commands where possible

## Documentation impact

When behavior changes:

- include or update `DOC DELTA`
- preserve single source of truth
- update existing docs before adding new docs
- remove or consolidate obsolete docs when needed

## Terminology

When using acronyms or overloaded terms:

- expand on first use
- consult `architecture/TERMINOLOGY_GLOSSARY.md` when present
- do not introduce project-local acronyms unless explicitly defined
- use **G** / **CM** prefixes — not bare `L0`–`L3`

## Output expectations

For low-risk work, end with:

```text
## COMPLIANCE
- AEP: OK / NOT-REQUIRED / BLOCKED
- Architecture: OK / ISSUE
- Overlay: OK / NOT-APPLICABLE / UNKNOWN
- Tests: OK / MISSING
- Docs: OK / UPDATE
- Scope: OK / EXPANDED
- Decision: PROCEED / STOP
```

For high-risk work, use the full `## COMPLIANCE REPORT` from `constitution/AI_ENFORCEMENT.md`.
