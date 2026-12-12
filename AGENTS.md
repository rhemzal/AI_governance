# AGENTS.md — AI Governance Projection

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it into another repository, keep this line to preserve traceability._

## Import scope (bundle-aware)

Read the host instructions first. Merge an entry point without replacing host files.
Resolve code, commands and `governance/LOCAL_OVERLAY.md` from the project root.
Resolve kit references from this file's directory (usually `vendor/AI_governance/`).
Load only overlay rows whose **Load when** matches the task, including in this kit.

Use the declared import selection. The manifest lists available bundles.
Repair a missing baseline before affected work. Skip absent optional references
unless needed, then obtain them at the same pin. Minimal omits `ci/`. If Gate A3
applies, obtain `ci/ARCHITECTURE_GATES.md` at that pin or upgrade before proceeding.

Defaults unless the operator chooses otherwise are `standard`, Governance Level **G2**,
CI Maturity **CM0** and **tier A**. Assessment ends at A. Tier B/C needs authorization
and a verified host path (`usage/ADOPTION_SCOPE_AND_HOSTS.md`). Outside Cursor or
VS Code + Copilot, stay on A. Never assume skills or Stop hooks are active.

## Before editing

Read `constitution/AI_RULES.md` and `constitution/AI_ENFORCEMENT_DAILY.md`.
Follow `constitution/AI_ENFORCEMENT.md` §§1.2–1.4 for authority and evidence.
Identify the requested outcome, permitted effects and observable checks.
For analysis or planning only, leave the tree untouched. Obtain explicit authority
for push, merge, publishing, deployment or destructive effects.

- Routine reversible work needs a brief scope and verification statement.
- For HIGH risk, dependent non-trivial steps, handoff or concurrency, prepare an
  Autonomous Execution Plan (AEP) per `usage/AEP_VALIDATION.md`. Declare READY
  with authorized paths, steps, checks, criteria and repair budget, or BLOCKED
  with the missing decision. Stop only the affected work.
- Use full enforcement before changing architecture or dependencies, public
  contracts, interfaces, security, error handling, systems of record, CI gates
  or canonical governance. Include affected files, evidence and an architecture
  decision record when Architecture Selection and Gate A3 require it.

## Finish the assignment

1. Discover local checks in `make` targets or `DEVELOPMENT.md`. Use non-interactive
   commands with timeouts. Start with the smallest diagnostic test.
2. After each milestone, compare the actual result with each original criterion.
   For behavior changes, check the public outcome independently. A passing command
   proves only what it exercised. If work remains, investigate and perform the
   next authorized step without waiting for a reminder.
3. On failure, preserve the first useful signal, diagnose, make the smallest
   compliant repair and rerun. Never weaken a test or reset the budget. At a real
   blocker or exhausted budget, record the missing evidence and next decision.
4. Bind results to the tested revision, diff and environment. Recheck stale results.
   Report unmet criteria and task status. Update existing docs and include DOC DELTA
   for behavior changes. End with the daily `## COMPLIANCE` or, for high risk,
   the full `## COMPLIANCE REPORT` from `constitution/AI_ENFORCEMENT.md`.

## Method triage

Consult relevant sections only. Apply `constitution/AI_RULES.md` §6.5 with
`usage/AI_ENGINEERING_METHODS.md` and `usage/ENGINEERING_METHODS_ADOPTION.md`.
For governance depth use `constitution/ADAPTIVE_GOVERNANCE.md`. For decisions use
`architecture/ARCHITECTURE_DECISION_FRAMEWORK.md`. Follow terminology and corpus
limits in `architecture/TERMINOLOGY_GLOSSARY.md`. Consult `architecture/README.md`
before retrieval. When imported, use `usage/PROACTIVE_TRIGGER_MAP.md` for risk,
`usage/DEBUGGING_INDEX.md` for diagnosis (Prompt 7 first if unclear), and
`usage/AI_PRODUCTIVITY_CALIBRATION.md` for estimates. Avoid calendar estimates
in phases 0–1 and invented human durations.
