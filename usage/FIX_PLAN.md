# Fix Plan — AI_governance kit

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance)._

## Active backlog — 2026-12-01

**Baseline:** `768e2028eaabf943cb6b68e077d891db16f90332` (merged PR #34).

**Report:** [AUDIT_REPORT.md](AUDIT_REPORT.md), latest focused CI audit dated 2026-12-01; the 2026-11-30 release audit and September findings remain historical baseline evidence.

**Wave 8 closure (2026-12-01):** Complete for experimental `v0.3.1`; stable manifest `1.0` remains open pending one tagged downstream adopter cycle. See the release-closure record in `AUDIT_REPORT.md`.

**State:** A-01/A-02 are merged in PR #36. A-03/A-04/A-05/A-07 are implemented and regression-verified in PR #37 (effective on merge). A-06 advisory-evidence repair is regression-verified with the claim-card registry. A-08–A-17 have recorded repairs; the A-09 residual is now implemented and regression-verified in the current worktree. The 2026-11-30 release audit rechecked Waves 0–7, found no open High finding, and resolved A-18. A-20/A-21/A-22 have documentation repairs in the current worktree; their guidance scenarios are manually checked, while live adopter behavior remains untested. A-23–A-32 are implemented and regression-verified in the current worktree. A-09 and A-33–A-42 are implemented and regression-verified in the current worktree; the complete repo-local gate suite passes. No fresh Copilot session or downstream adopter run is claimed. Experimental tag `v0.3.1` is published with manifest `0.2`; one tagged downstream adopter cycle remains open, so stable manifest promotion is not established.

Prioritize safe adoption and truthful verification before adding enforcement. Fix existing checks with small negative fixtures; do not introduce a general script pack, agent orchestrator, mandatory extra reviewers, or broad new process. Existing tests passing is compatible with uncovered defects.

### Repair themes in priority order

Each row is a focused repair theme with acceptance criteria, not a new workflow mandate. Keep implementation PRs small, use the existing ADR process for affected normative decisions, and stop expanding a theme once its demonstrated risk is addressed.

| Priority            | Theme / findings                                                   | Target paths                                                                                                                                    | Smallest useful change                                                                                                                                     | Acceptance evidence                                                                                                                                              |
| ------------------- | ------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| P0 — implemented    | Safe copy import — A-01, A-02                                      | `usage/HOW_TO_IMPORT.md`, `usage/ADOPTION_BUNDLES.md`, `kit-manifest.yml`, agent projections, affected normative context and import CI guidance | Preserve project-owned instructions/meta files; surface collisions; reconcile required context with selected bundles; separate kit-wide and adopter checks | Existing-file sentinel fixture preserves host content; empty minimal/standard/optional/full copies resolve applicable prerequisites; missing required files fail |
| P1 — implemented    | Reliable boundary recipes — A-03                                   | `usage/BOUNDARY_GATE_RECIPES.md`, starter §3                                                                                                    | Detect path/scanner errors and ordinary forbidden imports; state limits                                                                                    | Missing paths and direct/from/indented/relative forbidden imports fail; allowed dependencies pass                                                                |
| P1 — implemented    | AEP declaration detection — A-07                                   | `ci/validate_aep.py`, `ci/tests/test_validate_aep.py`, `usage/AEP_VALIDATION.md`, related guidance if needed                                    | Recognize or explicitly reject alternate fences; keep absent plans advisory                                                                                | Existing 12 tests plus canonical/indented/tilde/longer/multiple/unfinished-fence regressions; valid recognized plans pass                                        |
| P1 — implemented    | ADR correctness and starter parity — A-04, A-05                    | `.github/workflows/adr-required.yml`, starter §4                                                                                                | Require an existing eligible added/updated record; fetch comparison revisions; exclude deletion/template loopholes                                         | PR-style checkout works; no-ADR/deleted-ADR/rename-away/template-only negatives fail; qualifying decision passes                                                 |
| P2 — implemented    | Useful advisory evidence — A-06                                    | Waiver and DOC DELTA workflows, starter §6 and §7                                                                                               | Inspect section-local non-placeholder values; retain advisory severity                                                                                     | Empty templates warn; unrelated matching prose does not suppress warnings; populated sections and doc-only changes stay quiet; both checks exit 0                |
| P2 — implemented    | One applicability and gate contract — A-09, A-10, A-16             | Constitution/daily enforcement, architecture/interface gates, matrix, contributing/import/overlay projections                                   | Decide A3 timing; enumerate A4/A5/I5; qualify G/CM; reconcile reporting, ADR/test applicability, interface authority and automation scope                  | Complete gate-ID/timing comparison; G0, reversible G1, CM0 without tests, and high-risk scenarios agree; interactive and automation modes have consistent rules  |
| P2 — implemented    | Architecture selection examples — A-11, A-12                       | Quality-attributes RAG note, architecture style matrix, corresponding framework references                                                      | Correct dependency prohibition; make exactly-once requirement-dependent                                                                                    | Core-to-adapter violation rejected, inward dependency allowed; suitable at-least-once/idempotent streaming remains eligible                                      |
| P2 — implemented    | Accurate enforcement status — A-08                                 | Enforcement matrix and trigger guidance; workflow implementation only if required statuses are selected                                         | Separate policy, check execution, and branch enforcement; prevent path-filter pending checks before a required-status rollout                              | Dated metadata matches docs; governance, usage-only and Python-only PRs get intended status; no automatic protection change                                      |
| P2/P3 — implemented | Current release/setup/navigation guidance — A-13, A-14, A-15, A-17 | README, version mapping, ADR-0008/0009 status, release checklist, VS Code setup, audit playbook, local-link scope                               | Describe untagged releases truthfully; reconcile merged ADR status; update extension guidance; fix relative links; remove residual finding quota           | Advertised pins resolve; release states agree; official setup source checked; local links resolve; zero-defect audit satisfies the playbook                      |

### Focused review repairs — 2026-12-01

| Priority       | Finding                                                                     | Target paths                                                                                                         | Smallest useful change                                                                                                                   | Acceptance evidence                                                                                                                                                                   |
| -------------- | --------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Addressed (P1) | A-20 — Required CM0 check conflicts with path-filtered adopter starter      | `usage/CI_MINIMUM_ADOPTION.md`, `usage/CI_STARTER_WORKFLOWS.md`                                                      | Keep filtered workflow optional; allow PR/manual evidence where universal status checks are unavailable.                                 | Guidance warns against requiring filtered status and states no paid GitHub feature is mandated; code-only skip and benign evidence routes are scenario-reviewed in `AUDIT_REPORT.md`. |
| Addressed (P1) | A-21 — D1 has no explicit CM3 adopter evidence route                        | `usage/ADOPTION_ENFORCEMENT_CONTRACT.md`, `usage/CI_STARTER_WORKFLOWS.md`, `ci/DOC_GATES.md`                         | Document D1's CM3 review evidence and clarify that current CI checks D5, not semantic duplication.                                       | CM3 contract specifies canonical-source review and duplicate disposition; duplicate/no-duplicate cases are scenario-reviewed in `AUDIT_REPORT.md`; no CI scanner is claimed.          |
| Addressed (P2) | A-22 — Manual AEP review checklist omits §6.5 method evidence               | `usage/AEP_VALIDATION.md`, `.github/pull_request_template.md`                                                        | Add a manual review checklist in the AEP spec and link to it from the PR template; preserve schema version 1 and routine-work exception. | Missing-method and complete-evidence cases plus the routine-work exception are scenario-reviewed in `AUDIT_REPORT.md`; existing local suites pass; no new schema or CI gate.          |
| Addressed (P2) | A-23 — Successful acceptance-command exit is labeled as task verification   | `ci/run_task_acceptance_check.sh`, `ci/gate_tests/test_workflow_acceptance.py`, `usage/AI_RUN_EVIDENCE.md`, ADR-0016 | Report command execution separately; reserve task-level `VERIFIED` for explicit acceptance-criteria evidence.                            | Passing commands now record `Task outcome: NOT ASSESSED` and command PASS; nonzero exit remains FAIL and propagates. Runner regressions and full gate suite pass.                     |
| Addressed (P2) | A-24 — Runner reports VERIFIED without a known source revision              | `ci/run_task_acceptance_check.sh`, `ci/uncommitted_diff_identity.py`                                                 | Fail closed on unknown source identity or require an immutable alternative.                                                              | Non-Git execution stops before running the command or writing evidence; committed and dirty Git-state controls pass.                                                                  |
| Addressed (P2) | A-25 — Ignored build inputs are absent from tested-state identity           | `ci/uncommitted_diff_identity.py`, `ci/run_task_acceptance_check.sh`, `usage/AI_RUN_EVIDENCE.md`                     | Keep source-tree identity separate from explicit executable/fixture/configuration identity.                                              | Changed ignored input content changes a separate declared-input identity; invalid, missing, symlinked, and outside-repository paths fail closed.                                      |
| Addressed (P1) | A-26 — Credential-bearing metadata and raw acceptance output are unredacted | `ci/run_task_acceptance_check.sh`, `ci/gate_tests/test_workflow_acceptance.py`, `usage/AI_RUN_EVIDENCE.md`           | Sanitize repository metadata and command display; avoid persisting raw output.                                                           | Credential/query and output sentinels are absent from evidence and logs; command fingerprint, status, exit result, and sanitized host remain reviewable.                              |
| Addressed (P3) | A-27 — Generated evidence does not state actual mode/environment            | `ci/run_task_acceptance_check.sh`, `ci/gate_tests/test_workflow_acceptance.py`, `usage/AI_RUN_EVIDENCE.md`           | Record actual invocation mode/context or mark unavailable fields for task-owner completion.                                              | Direct mode and the workflow marker are distinguished; observed OS, architecture, and Python version replace generic environment text. Live workflow dispatch remains untested.       |
| Addressed (P2) | A-28 — Minimal high-risk guidance depends on an omitted architecture gate   | `AGENTS.md`, `.github/copilot-instructions.md`, `usage/ADOPTION_BUNDLES.md`                                          | Require same-pin fetch/upgrade before affected architecture work when Gate A3 is omitted.                                                | Actual minimal snapshot omits `ci/ARCHITECTURE_GATES.md` but its guidance requires same-pin retrieval or upgrade before proceeding.                                                   |
| Addressed (P2) | A-29 — Copilot projection routes to workspace skills absent from bundles    | `.github/copilot-instructions.md`, `usage/ADOPTION_BUNDLES.md`, `usage/HOW_TO_IMPORT.md`                             | Make skill routes conditional on installed host paths and describe the Tier B scope.                                                     | Actual minimal/standard/full snapshots omit `.github/skills/`; docs say Tier B installs only `governed-work`. No live skill discovery is claimed.                                     |
| Addressed (P2) | A-30 — Full bundle includes Tier C files despite the published exclusion    | `kit-manifest.yml`, `usage/ADOPTION_SCOPE_AND_HOSTS.md`, `ci/bundle_tests/test_import_bundle.py`                     | Exclude the spec-gates projection and retain pinned-source opt-in.                                                                       | Actual-manifest regression now confirms full has no `governance/experimental/spec_gates/` paths; Tier C installer tests still pass.                                                   |
| Addressed (P3) | A-31 — Tier C hook route is present in baseline Copilot instructions        | `.github/copilot-instructions.md`, Tier C route template and installer tests                                         | Keep the hook route only in the opt-in template.                                                                                         | Baseline instructions contain no Tier C route; opt-in installer tests confirm the route is still added. Native dispatch remains unverified.                                           |
| Addressed (P3) | A-32 — Activation smoke test claims routing coverage it does not assert     | `ci/gate_tests/test_work_procedures.py`, `usage/HOW_TO_IMPORT.md`                                                    | Narrow the test and guide wording to the paths they actually check.                                                                      | Test name/docstring and import guidance say the smoke checks copied files only; fresh-session routing remains a separate host check.                                                  |

### Focused CI audit findings — disposition (2026-12-01)

All eleven findings are implemented and regression-verified in the current worktree; the worktree is not a released-tree attestation.

| Priority | Finding                                                                 | Target paths                                                                                        | Smallest useful change                                                                        | Acceptance evidence                                                                                                 | Status   |
| -------- | ----------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | -------- |
| P2       | A-09 residual — A3 retains an unqualified ADR requirement               | `ci/ARCHITECTURE_GATES.md`, `usage/ENFORCEMENT_MATRIX.md`                                           | Qualify the final A3 rule by G3/G4 and match its warning/block action.                        | G3 remains non-blocking; G4 requires an ADR; matrix and gate agree.                                                 | Verified |
| P1       | A-33 — Opt-in installer omits the documented Copilot trailer hook       | `governance/experimental/spec_gates/install-and-project.sh`, opt-in tests/docs                      | Preserve or explicitly apply the local hook patch during projection.                          | Installed hook removes only the exact Copilot trailer; other trailer behavior remains unchanged.                    | Verified |
| P2       | A-34 — Opt-in guide describes obsolete acceptance outcomes              | `governance/experimental/spec_gates/OPT_IN_STACK.md`                                                | Describe `NOT ASSESSED` separately from command `PASS`/`FAIL`.                                | Passing and failing runner executions match the documented evidence and exit status.                                | Verified |
| P1       | A-35 — D5 implementation omits documented directories and overlap cases | `ci/DOC_GATES.md`, `.github/workflows/doc-hygiene.yml`                                              | Align the gate's scope with the D5 implementation and cover both link and overlap conditions. | Linked/unlinked and overlap/consolidation fixtures produce the declared result across all in-scope doc directories. | Verified |
| P2       | A-36 — DOC DELTA does not rerun on PR body-only edits                   | `.github/workflows/doc-delta-advisory.yml`, `usage/CI_STARTER_WORKFLOWS.md`                         | Add `edited` and align the event lists.                                                       | A body-only edit schedules the advisory without a source push.                                                      | Verified |
| P1       | A-37 — DOC DELTA skips behavior-bearing governance/workflow changes     | `.github/workflows/doc-delta-advisory.yml`, `ci/DOC_GATES.md`                                       | Remove broad execution-bearing path exemptions or require explicit evidence for them.         | Governance-installer and gate-workflow-only changes with empty DOC DELTA trigger the declared evidence action.      | Verified |
| P2       | A-38 — Acceptance-runner changes do not trigger runner regressions      | `.github/workflows/doc-hygiene.yml`                                                                 | Include the acceptance runner and identity helper in trigger paths.                           | A PR changing either source alone schedules and runs `test_workflow_acceptance.py`.                                 | Verified |
| P2       | A-39 — A2 merge-block action ignores G/CM thresholds                    | `ci/ARCHITECTURE_GATES.md`, `usage/ENFORCEMENT_MATRIX.md`, `usage/ADOPTION_ENFORCEMENT_CONTRACT.md` | Qualify blocking by G level and adopter promotion.                                            | G2, G3, and CM2-advisory scenarios have consistent outcomes.                                                        | Verified |
| P1       | A-40 — T1 starter passes without executing tests                        | `usage/CI_STARTER_WORKFLOWS.md` §2                                                                  | Fail closed until an actual repo-local test command is configured.                            | Unconfigured starter fails; configured command runs and propagates its status.                                      | Verified |
| P1       | A-41 — A1 starter passes without checking boundaries                    | `usage/CI_STARTER_WORKFLOWS.md` §3                                                                  | Fail closed until an actual boundary check is configured.                                     | Unconfigured starter fails; forbidden fixture fails and allowed control passes.                                     | Verified |
| P2       | A-42 — Overlay alone cannot promote DOC DELTA to a failing check        | `usage/CI_STARTER_WORKFLOWS.md` §7, `.github/workflows/doc-delta-advisory.yml`                      | State that adopters must wire the workflow exit behavior as well as declare policy.           | Advisory warns/passes; `required` fails without evidence and passes with evidence; invalid mode fails closed.       | Verified |

### Repo-local verification approach for focused audit repairs

This records how this audit repair set is verified; it is not a new adopter gate.

| Repair type                                      | Repo-local verification                                                                                                                                                                                                                                                                                               | What the result does not prove                                                                                                                                                              |
| ------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Executable gate, workflow, or validator behavior | Add or extend a real `ci/gate_tests/` or `ci/tests/` regression with a violating case and a benign control. Run the focused test first, then the suite the kit workflow runs (`DEVELOPMENT.md`).                                                                                                                      | A kit fixture does not prove a downstream adopter wired the same gate or configured branch protection.                                                                                      |
| Documentation-only policy or review route        | Exercise a realistic violating scenario and a benign control against the normative source and affected projections; record the manual disposition in `usage/AUDIT_REPORT.md`. Also run local link/format checks and applicable existing regression suites. Do not treat grep-only checks as proof of semantic review. | This verifies that the written route covers the scenario; it does not prove a real reviewer or adopter followed it. Live host behavior must remain an explicit limitation unless exercised. |

For A-20–A-22, the documentation scenarios and controls are recorded in `usage/AUDIT_REPORT.md`; the local test suites check existing executable contracts, not human judgment.

### Ordering and decisions

- Safe imports are merged; P1 boundary/AEP/ADR input repairs are verified. A-06 advisory evidence now warns on empty templates and ignores mentions outside the section. A-01 through A-17 have recorded repairs; the A-09 residual is resolved in the current worktree. A-10 and A-16 remain closed. Experimental `v0.3.1` is published; the tagged downstream adopter cycle and stable promotion remain open.
- Repair demonstrated detection gaps before presenting green checks as substantive evidence. A populated plan or ADR still needs review of meaning and authority.
- Gate A3 timing is recorded: recommended at Governance Level G3, mandatory at G4, and required for adopters at CI Maturity CM3. Stable manifest promotion is still not claimed.
- Branch protection is **not** a prerequisite for repairs. If the maintainer wants required checks, prepare compatible statuses first and make that policy decision separately. Preserve adaptive governance for solo use.
- Tag creation and manifest `1.0` promotion remain separate maintainer decisions. Do not publish a tag just to reconcile stale text.

### Retest and closure

| Checkpoint             | Required evidence                                                                                                                        | Current state                                                                                                                                                                                                                                                                                    |
| ---------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Finding remediated     | Implemented repair; original failing scenario now behaves correctly; unaffected control still works                                      | A-01–A-17 and A-23–A-42 have recorded repairs in the current worktree; A-20–A-22 documentation scenarios and local suites are recorded in `AUDIT_REPORT.md`. The 2026-12-01 gate suite passed 241 tests. Live adopter behavior remains untested; stable manifest promotion is still not claimed. |
| Wave 7 closure         | At least three distinct drift scenarios recorded; no open High finding                                                                   | Four current scenarios detected; no open High; see the 2026-11-30 audit report                                                                                                                                                                                                                   |
| Clean release audit    | Material findings repaired or explicitly dispositioned with rationale; applicable wave exit criteria rechecked against an exact revision | Waves 0–7 recorded; A-18 resolved; working-tree audit is not a released-tree attestation                                                                                                                                                                                                         |
| Stable bundle contract | Selected-bundle adoption works; one tagged stable cycle; release mapping and remaining checklist conditions satisfied                    | Not established                                                                                                                                                                                                                                                                                  |

Record the new SHA and environment beside retest results; retain original failure evidence. A passing doc-hygiene job or merge of this audit PR closes no finding by itself. This plan waives none.

---

## Historical fix plan — 2026-07-11

Preserved as recorded. “All waves complete” and “PASS” below refer to the earlier audit, not the active backlog.

<details>
<summary>July 2026 plan (historical record)</summary>

## Active wave plan (2026-07-11 — full consistency audit)

**Scope:** `release` per `usage/AUDIT_PLAYBOOK.md` (Waves 0–8).  
**Status:** **All waves complete** (2026-07-11).  
**Report:** `usage/AUDIT_REPORT.md` — PASS, no open High findings.

### Wave status

| Wave | Theme                        | Status                                                                         |
| ---- | ---------------------------- | ------------------------------------------------------------------------------ |
| 0    | Baseline & scavenger         | **Done**                                                                       |
| 1    | Level taxonomy (G vs CM)     | **Done** — ADR-0007, glossary, ADAPTIVE_GOVERNANCE                             |
| 2    | Gate × maturity alignment    | **Done** — `ENFORCEMENT_MATRIX`, `ci/*.md`                                     |
| 3    | Bundle & import graph        | **Done** — minimal manifest + bundle-aware agents                              |
| 4    | Agent projections parity     | **Done** — Overlay in COMPLIANCE; Copilot → AGENTS triage                      |
| 5    | Enforceability & dogfooding  | **Done** — matrix kit exceptions; AEP doc-only escape                          |
| 6    | Theory & architecture corpus | **Done** — theory notes in AUDIT_REPORT                                        |
| 7    | Red-team retest              | **Done**                                                                       |
| 8    | Release closure              | **Done** — `CHANGELOG.md` v0.3.0; `VERSIONING.md` updated; **git tag pending** |

### Remaining maintainer actions (post-wave)

| Action                   | Owner      | Notes                                                            |
| ------------------------ | ---------- | ---------------------------------------------------------------- |
| Git tag `v0.3.0`         | Maintainer | Changelog section cut; tag when ready                            |
| Manifest `1.0` promotion | Maintainer | See `usage/RELEASE_READINESS.md` — after one stable tagged cycle |
| Offline-first RAG depth  | Optional   | Low-priority theory bridge per AUDIT_REPORT Wave 6               |

---

## Completed work (prior audits — archive)

### Wave audit fixes (2026-07-11) — **Done**

All items H-01 through L-03 from `usage/AUDIT_REPORT.md`.

### Immediate fixes (2026-07-05 audit) — **Done**

| ID        | Item                                         |
| --------- | -------------------------------------------- |
| A-01      | Bundle root meta docs in `standard`          |
| A-02      | Doc hygiene checklist in `DEVELOPMENT.md`    |
| A-03      | Version mapping in `VERSIONING.md`           |
| A-04–A-10 | Audit findability, kit CI, agent projections |

## Related Documents

- `usage/AUDIT_PLAYBOOK.md`
- `usage/AUDIT_REPORT.md`
- `usage/RELEASE_READINESS.md`
- `adr/ADR_0007_Governance_Level_vs_CI_Maturity.md`

</details>
