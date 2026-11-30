# Fix Plan — AI_governance kit

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance)._

## Next work after PR #64 (2026-11-27)

The following priorities apply to the optional tooling. Tier A remains the general adoption path. Findings, controls and the audited revision are in the [post-merge audit](AUDIT_REPORT.md#adoption-readiness-after-pr-64-2026-11-27).

1. **Preserve host choices on install and reinstall.** Start in `governance/experimental/spec_gates/install-opt-in-stack.sh` and its existing [installer tests](../ci/gate_tests/test_install_opt_in_stack.py). Use a disposable project with a local Cursor hook, workflow, modified skill and a recording CLI stub. After two installs, the host entries must still work, each selected kit hook and workflow must appear once, and the installer must make zero sandbox-changing CLI calls. Preserve a conflicting host file or report the conflict before changing it. Keep the candidate continuation rule selectable for the trial and use the prior rule by default until a comparison supports promotion. An existing customized rule must survive.
2. **Make the saved acceptance command usable in the next shell.** In the [acceptance runner](../ci/run_task_acceptance_check.sh), resolve an explicit task override first, then the generated host wrapper when present, then the existing kit default in its own checkout. Exercise a fresh shell and the workflow's empty `verify` input. The host fixture must record VERIFIED on green and BLOCKED on red with the original return code. Cover an explicit override and a missing command as separate controls. Use an observable check of the assigned outcome so a passing subtask cannot close the task.
3. **Replay one genuine premature finish in native Cursor.** Capture the original assignment, remaining criterion, last tool action, reason for stopping, workspace SHA, visible model/build and effective rule. Keep host-specific material in the adopter's own records. If approval, cancellation or a tool limit explains the stop, route it there. For an unexplained voluntary stop, freeze an independent check that fails on the partial result and passes on a complete reference. Run the [existing paired procedure](../tooling/BENCHMARK_SCENARIOS.md#cursor-continuation-after-a-passing-milestone) on that task in fresh Agent windows. Choose the candidate for one adopter only if the baseline shows a premature stop, all three candidate first attempts finish without a human nudge, and the plan-only control leaves the tree clean. If both arms pass, keep the result as a tie. Try native `/goal` separately only if the candidate still stops early.

The suggested next implementation PR covers item 1. The first two items can be verified locally with ordinary fixtures. Extending the Stop loop, adding an orchestrator or expanding the paid Harbor matrix can wait for a reproduced gap in one of these controls.

## Active backlog — 2026-09-27

**Baseline:** `768e2028eaabf943cb6b68e077d891db16f90332` (merged PR #34).

**Report:** [AUDIT_REPORT.md](AUDIT_REPORT.md), current September audit.

**State:** A-01/A-02 are merged in PR #36. A-03/A-04/A-05/A-07 are implemented and regression-verified in PR #37 (effective on merge). A-06 advisory-evidence repair is regression-verified with the claim-card registry. A-08–A-17 are repaired in the 2026-11-03 documentation pass recorded in `usage/AUDIT_REPORT.md`. Release closure and the unpublished `v0.3.0` tag are still open. The original audit and July closure are historical evidence.

Prioritize safe adoption and truthful verification before adding enforcement. Fix existing checks with small negative fixtures; do not introduce a general script pack, agent orchestrator, mandatory extra reviewers, or broad new process. Existing tests passing is compatible with uncovered defects.

### Repair themes in priority order

Each row is a focused repair theme with acceptance criteria, not a new workflow mandate. Keep implementation PRs small, use the existing ADR process for affected normative decisions, and stop expanding a theme once its demonstrated risk is addressed.

| Priority         | Theme / findings                                                   | Target paths                                                                                                                                    | Smallest useful change                                                                                                                                     | Acceptance evidence                                                                                                                                              |
| ---------------- | ------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| P0 — implemented | Safe copy import — A-01, A-02                                      | `usage/HOW_TO_IMPORT.md`, `usage/ADOPTION_BUNDLES.md`, `kit-manifest.yml`, agent projections, affected normative context and import CI guidance | Preserve project-owned instructions/meta files; surface collisions; reconcile required context with selected bundles; separate kit-wide and adopter checks | Existing-file sentinel fixture preserves host content; empty minimal/standard/optional/full copies resolve applicable prerequisites; missing required files fail |
| P1 — implemented | Reliable boundary recipes — A-03                                   | `usage/BOUNDARY_GATE_RECIPES.md`, starter §3                                                                                                    | Detect path/scanner errors and ordinary forbidden imports; state limits                                                                                    | Missing paths and direct/from/indented/relative forbidden imports fail; allowed dependencies pass                                                                |
| P1 — implemented | AEP declaration detection — A-07                                   | `ci/validate_aep.py`, `ci/tests/test_validate_aep.py`, `usage/AEP_VALIDATION.md`, related guidance if needed                                    | Recognize or explicitly reject alternate fences; keep absent plans advisory                                                                                | Existing 12 tests plus canonical/indented/tilde/longer/multiple/unfinished-fence regressions; valid recognized plans pass                                        |
| P1 — implemented | ADR correctness and starter parity — A-04, A-05                    | `.github/workflows/adr-required.yml`, starter §4                                                                                                | Require an existing eligible added/updated record; fetch comparison revisions; exclude deletion/template loopholes                                         | PR-style checkout works; no-ADR/deleted-ADR/rename-away/template-only negatives fail; qualifying decision passes                                                 |
| P2 — implemented | Useful advisory evidence — A-06                                    | Waiver and DOC DELTA workflows, starter §6 and §7                                                                                               | Inspect section-local non-placeholder values; retain advisory severity                                                                                     | Empty templates warn; unrelated matching prose does not suppress warnings; populated sections and doc-only changes stay quiet; both checks exit 0                |
| P2               | One applicability and gate contract — A-09, A-10, A-16             | Constitution/daily enforcement, architecture/interface gates, matrix, contributing/import/overlay projections                                   | Decide A3 timing; enumerate A4/A5/I5; qualify G/CM; reconcile reporting, ADR/test applicability, interface authority and automation scope                  | Complete gate-ID/timing comparison; G0, reversible G1, CM0 without tests, and high-risk scenarios agree; interactive and automation modes have consistent rules  |
| P2               | Architecture selection examples — A-11, A-12                       | Quality-attributes RAG note, architecture style matrix, corresponding framework references                                                      | Correct dependency prohibition; make exactly-once requirement-dependent                                                                                    | Core-to-adapter violation rejected, inward dependency allowed; suitable at-least-once/idempotent streaming remains eligible                                      |
| P2               | Accurate enforcement status — A-08                                 | Enforcement matrix and trigger guidance; workflow implementation only if required statuses are selected                                         | Separate policy, check execution, and branch enforcement; prevent path-filter pending checks before a required-status rollout                              | Dated metadata matches docs; governance, usage-only and Python-only PRs get intended status; no automatic protection change                                      |
| P2/P3            | Current release/setup/navigation guidance — A-13, A-14, A-15, A-17 | README, version mapping, ADR-0008/0009 status, release checklist, VS Code setup, audit playbook, local-link scope                               | Describe untagged releases truthfully; reconcile merged ADR status; update extension guidance; fix relative links; remove residual finding quota           | Advertised pins resolve; release states agree; official setup source checked; local links resolve; zero-defect audit satisfies the playbook                      |

### Ordering and decisions

- Safe imports are merged; P1 boundary/AEP/ADR input repairs are verified. A-06 advisory evidence now warns on empty templates and ignores mentions outside the section. A-01 through A-17 have a recorded repair. Release closure and the unpublished `v0.3.0` tag remain open. Do not reopen A-09, A-10, or A-16 as the next theme.
- Repair demonstrated detection gaps before presenting green checks as substantive evidence. A populated plan or ADR still needs review of meaning and authority.
- Gate A3 timing is recorded: recommended at Governance Level G3, mandatory at G4, and required for adopters at CI Maturity CM3. Release closure is still not claimed.
- Branch protection is **not** a prerequisite for repairs. If the maintainer wants required checks, prepare compatible statuses first and make that policy decision separately. Preserve adaptive governance for solo use.
- Tag creation and manifest `1.0` promotion remain separate maintainer decisions. Do not publish a tag just to reconcile stale text.

### Retest and closure

| Checkpoint             | Required evidence                                                                                                                        | Current state                                                                                  |
| ---------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| Finding remediated     | Implemented repair; original failing scenario now behaves correctly; unaffected control still works                                      | A-01–A-17 have a recorded repair. Release closure is still not claimed.                        |
| Wave 7 closure         | At least three distinct drift scenarios recorded; no open High finding                                                                   | High A-01 has a verified repair; full wave/release closure is not claimed by the scoped retest |
| Clean release audit    | Material findings repaired or explicitly dispositioned with rationale; applicable wave exit criteria rechecked against an exact revision | Not established                                                                                |
| Stable bundle contract | Selected-bundle adoption works; one tagged stable cycle; release mapping and remaining checklist conditions satisfied                    | Not established                                                                                |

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
