# Copilot Instructions — AI Governance Projection

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it into another repository, keep this line to preserve traceability._

This file is a concise projection for GitHub Copilot.
It is not a separate source of truth. For full method triage and bundle rules, see `AGENTS.md`.

## Import scope (bundle-aware)

Use the declared kit root (normally `vendor/AI_governance/`) for kit-document references; use the project root for code, commands and the local overlay. Preserve host instructions and merge an entry point; never replace the host Copilot file. Required baseline context must exist; only optional/add-on references may be skipped. See `AGENTS.md` → Import scope; the manifest catalog is not an import-selection record.

## Adoption defaults

Prefer bundle `standard`, Governance Level **G2**, CI Maturity **CM0**, and adoption **tier A** unless the operator chose otherwise. Assessment ends at tier A; do not install tier B/C without authorization and a verified host path (`usage/ADOPTION_SCOPE_AND_HOSTS.md`).

## Quick rules

- Produce an Autonomous Execution Plan (AEP) for HIGH-risk work, dependent non-trivial steps, handoff, or concurrency (`usage/AEP_VALIDATION.md` when present).
- If verification fails, use the Autonomous Verification & Repair (AVR) loop within the declared repair budget before asking the operator.
- For behavior changes, include DOC DELTA.
- For high-risk changes, use the full `## COMPLIANCE REPORT` from `constitution/AI_ENFORCEMENT.md`.
- High-risk = architecture boundaries, public contracts, CI gates, interface behavior, security, error model. This sets verification depth; existing authorization still applies.
- Minimal omits `ci/`; if Gate A3 in `ci/ARCHITECTURE_GATES.md` applies but is absent, fetch it from the same pinned revision or upgrade the bundle before proceeding. Do not skip the gate or mix revisions.
- Follow the task mandate and action authority in `constitution/AI_ENFORCEMENT.md` §§1.2–1.4; bind results to revisions and report unmet acceptance criteria.
- Use non-interactive commands and wall-clock timeouts (`constitution/AI_RULES.md` §6.2).

## Workspace Agent Skills

- Use a workspace skill only when the host actually provides it at `.github/skills/<name>/SKILL.md` or exposes it through its runtime. Kit bundles do not include `.github/skills/`; Tier B's documented copy installs only `governed-work`. Do not assume `speckit-*` or other Superpowers skill entries are installed.
- Skills provide procedural context, not additional authority. Follow `AGENTS.md`, the constitution, the applicable overlay, and the active host's available tools.
- Verify skill discovery in a fresh Copilot session before claiming activation; file presence alone is not evidence.

## Read first

- Core rules: `constitution/AI_RULES.md`
- Daily work: `constitution/AI_ENFORCEMENT_DAILY.md`
- High-risk work: `constitution/AI_ENFORCEMENT.md`
- Adaptive governance (G0–G4): `constitution/ADAPTIVE_GOVERNANCE.md`
- AEP spec: `usage/AEP_VALIDATION.md`
- Terminology (G vs CM): `architecture/TERMINOLOGY_GLOSSARY.md` _(minimal+)_
- Architecture decisions: `architecture/ARCHITECTURE_DECISION_FRAMEWORK.md` _(minimal+)_
- Extended architecture/RAG: `architecture/README.md` _(optional architecture bundle or full)_

## How to work

- Keep changes small, scoped, and reviewable.
- For non-trivial work, apply `constitution/AI_RULES.md` §6.5 in existing task evidence: baseline/gap, acceptance observation, smallest method and uncertainty. Method selection and existing-project rollout are in `usage/AI_ENGINEERING_METHODS.md` and `usage/ENGINEERING_METHODS_ADOPTION.md` (minimal+). Follow adopted host controls; tool choices remain optional.
- Prefer updating existing documents over creating new large documents.
- Preserve normative/advisory separation:
  - rules and gates: `constitution/`, `ci/`
  - guidance/research: `usage/`, `research/`, `architecture/rag/`
- Do not expand scope silently.
- Do not ask the operator for information that can be found in the repo.

## Risk handling

Use routine mode for small, low-risk edits.

Use high-risk mode before changing:

- architecture boundaries
- dependency rules
- public contracts
- CLI/API/interface behavior
- CI/CD gates
- canonical governance documents
- security behavior
- error model
- system-of-record assumptions

High-risk work must include a full compliance report, an ADR when `constitution/AI_RULES.md` (Architecture Selection) and Gate A3 in `ci/ARCHITECTURE_GATES.md` require one, an explicit affected-file list, and verification evidence.

## AEP and verification

For HIGH-risk work, dependent non-trivial steps, handoff, or concurrency:

- produce AEP first; declare READY or BLOCKED
- include known paths, verification, acceptance criteria, and a repair budget
- refine the plan as discovery supplies evidence, within the mandate

Routine reversible work may use a concise scope and verification statement. File count alone does not determine risk.

Verification must use repo-local commands. Do not assume global test runners.

## Failure handling

If verification fails:

- use AVR loop: detect → diagnose → minimal compliant repair → rerun → report
- do not ask for help unless blocked or the repair budget is exhausted

## Testing diagnostics

When tests fail, do not default to long log archaeology.
Use the smallest useful scope, stop on first critical signal, capture minimal evidence, apply AVR loop, and rerun.
Do not weaken or delete tests to make the run pass.

See `usage/AI_TEST_EXECUTION_AND_DIAGNOSTICS.md` when present.

For troubleshooting/performance/debug work, start at `usage/DEBUGGING_INDEX.md` when present, then prompts/catalog as needed. When cause is unclear, run **Prompt 7** triage (max 3 pattern IDs) before Prompt 6 / fixes.

## Method triage (non-debugging)

When scope is unclear, triage methods before loading large corpora. Full corpus budget and entry points: **`AGENTS.md` → Method triage** (skip paths not in your bundle).

## Planning calibration

When `usage/AI_PRODUCTIVITY_CALIBRATION.md` is present: Phase 0–1 = no calendar ETA; plan scope-only; after closure offer ledger fields; human-duration only with `human_source` measured | calibrated_ratio | unknown. See `AGENTS.md`.

## Documentation

For behavior changes:

- include DOC DELTA
- preserve single source of truth
- avoid duplicate docs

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

## Related

- `AGENTS.md`
- `usage/HOW_TO_USE_WITH_COPILOT.md` _(when imported)_
- `usage/AEP_VALIDATION.md`
