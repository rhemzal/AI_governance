# Changelog

This project follows a lightweight changelog intended for governance-kit consumers.

## Unreleased

- Maintainer checks now cover repeated overlay selector paths. Harbor C1
  requires the exact refusal note. The separate comparison checks the
  assigned inputs before grading. Earlier free-text results remain historical.
  Import settings, Tier A instructions and Stop behavior are unchanged.

## v1.0.3-manifest — 2026-12-27

Stable follow-up cut of manifest contract `1.0`, published as signed tag
`v1.0.3-manifest` at commit `5659a9b33cb1498acdef5f08fe1f997083e767bc`.
The date is the UTC `published_at` date of the GitHub Release. Bundle names
and the manifest schema version are unchanged. These entries are the delta
from signed
[`v1.0.2-manifest`](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.2-manifest).
The immutable tag keeps its prepared-status documentation. Wave 8 technical
checks passed on the signed tag, and the public release was verified as
stable and Latest.

This patch fixes an incorrect success signal during optional Tier C installs.
It also makes release guidance checkable in the files an adopter actually
receives. The manifest stays at `1.0`. The default remains `standard`, G2, CM0
and Tier A. Confirm this tag on [GitHub Releases](https://github.com/rhemzal/AI_governance/releases)
before adopting it.

- **Tier A and B.** Refresh the selected files or advance the pinned checkout
  after review. No new tools or editor hooks are required.
- **Tier C (R1-01).** A blocking final check now returns its nonzero status
  and suppresses the completion message. A successful staging call still
  means the proposed snapshot awaits review. If the switch already happened,
  keep the active snapshot, `.prev` and your local edits. Repair the gaps,
  then run the source checkout's `check-opt-in-stack.sh` from the adopter
  root and run `bash ci/run_task_acceptance_check.sh`. Do not switch twice.
  Advisory profile gaps still pass in default mode.
- **Release documentation (A-55).** The copied changelog, version mapping
  and readiness declaration identify this cut. The pre-sign rehearsal checks
  the operator's tag, exact schema, active status and published links.
  Historical sections remain available. Byte verification stays separate.
- **Maintainers.** The existing hygiene job allows 120 seconds for the kit
  gate suite. No workflow or integration is enabled in adopters by default.

## v1.0.2-manifest — 2026-12-26

Stable follow-up cut of manifest contract `1.0`, published as signed tag
`v1.0.2-manifest` at commit `b677f8f77f38f4acc3fa61d4ab3c188e58f3d155`.
The date is the UTC `published_at` date of the GitHub Release. Bundle names
and the manifest schema version are unchanged. These entries are the delta
from signed
[`v1.0.1-manifest`](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.1-manifest).
The immutable tag keeps its candidate-status documentation. An independent
post-release audit confirmed the signature, publication and Wave 8 technical
checks. A-55 records that the signed `standard` and `full` copies still
describe the candidate pin. R1-01 remains an open Medium follow-up: installer
exit 0 is not proof of a complete Tier C install.

- [Tier C] Activate a reviewed snapshot once, keep the previous tree for
  rollback, refuse no-op acceptance commands on direct and saved routes, check
  projection tools before host writes, and report an incomplete Tier C install
  or a stale editor pin. Existing users of the experimental installer should
  re-run the two-call upgrade from this revision. After an upgrade from
  `v1.0.1-manifest`, retarget every Superpowers path, the version string and
  the pin commit in a preserved `governed-work` entry. Missing or conflicting
  pin data and failed or missing checksums block Tier C. Tier A and B defaults are
  unchanged. Hook integrations remain experimental.
- [Tier C] Offer a manual Copilot settings check with profile-switch reminders.
  Preserve existing tasks and refuse conflicting snapshot or submodule layouts
  before installation. Add an offline Copilot Stop pilot for maintainers.

- [Governance] Let readers reach new pages through declared topic indexes.
  D5 checks the path from the repository README and keeps PR overlap review.
  Use the navigation rule with the matching workflow when upgrading.
- [Import bundle change] Add usage and CI indexes to standard and a research
  index to the research add-on through existing directory selections.
  Check local Markdown links in every copied bundle. Links to files that a
  selection does not distribute point at the upstream kit repository. Import
  mechanics and tier defaults are unchanged.

- [Governance] Move the Spec Kit CLI pin from v1.2.5 to v1.5.1 and the
  Superpowers pin from v7.0.2 to v7.1.0. Refresh kit dogfood `specify`
  integrations without changing the spec-gates 0.7.1 pin. Adopter copy and
  in-place Superpowers upgrade blocks now use `vendor/superpowers/v7.1.0/`.
  Spec Kit 1.5.1 retired the core `taskstoissues` skill. The local Markdown
  link check skips generated `.specify/` templates, matching documentation
  gate D3.
- [Experimental] Upgrade the kit dogfood spec-gates pin and projection to v0.7.1,
  verify the release archive's pinned SHA-256 and Sigstore identity, and add a
  fail-closed Cursor/Grok `preToolUse` adapter that preserves Claude gate
  decisions. Document that Grok does not currently enforce `ask` for native
  `preToolUse` and that contract tests do not prove host dispatch.
- [CI] Flag unquoted and `0x`-prefixed 16-hex GPG long key IDs in selected
  snapshots. Keep 40-character Git commit SHAs allowed.

## v1.0.1-manifest — 2026-12-21

Stable follow-up cut of manifest contract `1.0`, published as signed tag
`v1.0.1-manifest` at commit `bca99da0ee8b33d6b3c75b353beead84637d78eb`.
Bundle names and the manifest schema version are unchanged. Selected content
adds kit licenses, excludes maintainer ledgers, and tightens public-neutrality
checks. Historical `v1.0.0-manifest` remains published and **unsigned**; do
not rewrite it.

### Public kit neutrality

- [Docs] Remove private downstream repository names, clone URLs, and lab host
  identifiers from adopter-facing and audit documentation. Prefer capability
  patterns and “named downstream adopter” wording already used in
  `RELEASE_READINESS.md`. Touches playbook, adoption guides, ADR-0013/0017,
  audit/fix records, and research case notes.
- [Governance-impacting] `LICENSE` and `LICENSE-CODE` are selected in `minimal`
  (and therefore every baseline). Maintainer ledgers `usage/AUDIT_REPORT.md` and
  `usage/FIX_PLAN.md` are excluded from all import bundles; see
  `usage/MAINTAINER_LEDGERS.md`.
- [Import bundle change] Keep captured Cursor host runs upstream and link
  to the pinned observations. Reject leftover upstream-only records on check.
  Re-adoption stages both kit licenses even when an older manifest omitted
  them. Conflicting kit terms require review. Root licenses remain host-owned.
- [CI] Check all nine selections using the importer's snapshot. Flag
  unreviewed GitHub repository targets, absolute home paths, configured
  identifiers and missing license files. Diagnostics omit matched values.
- [Docs] Remove host-local signing-key identity details from
  `RELEASE_READINESS.md` (distributed in `standard`). Neutrality gate now
  flags `.local` emails and 16-hex GPG long key IDs in selected snapshots.
- [Docs] Link `usage/MAINTAINER_LEDGERS.md` from the README maintainer hub.
- [Docs] Record that the `v1.0.1-manifest` content is on `main` and refresh
  the snapshot sizes in `usage/RELEASE_READINESS.md`. The signed tag and
  GitHub Release are published; current `main` records that state without
  rewriting the tag.
- [Fix] Treat agent gate lock-skip as UNVERIFIED on Stop (do not treat a deferred
  lock as verified completion).
- [Fix] Cursor and VS Code Stop adapters wait for a concurrent agent gate
  run and re-evaluate instead of treating an immediate lock-skip as the
  final result. A skip that remains after the wait is still UNVERIFIED.
  Decision: `adr/ADR_0022_Stop_Waits_For_Concurrent_Agent_Gate.md`.

### Continuity evidence (2026-12-12)

- [Docs] Withdraw the 011 live continuation rates. The agent evaluation guide now
  illustrates how to check the order of events before drawing a behavior claim.
- [Fix] Optional 011 research pilot only. `observe` screens scripted events and
  excludes them from live rates. `p2plan` lists historical IDs only. See the upstream
  011-R1 review and plan. No adopter configuration or required check changes.

### Kit verification and agent instructions (2026-12-12)

- [Fix] The kit's saved command, fallback and installer example run gate discovery,
  including public selector checks. Update the helper and runner together. Use
  `bash ci/kit_maintenance_acceptance_cmd.sh --print` only to obtain command text.
  Repeat checks that used the old print-only helper. The runner now displays
  command and task status separately. See ADR-0016 and `DEVELOPMENT.md`.
- [Docs] Condense both agent entry points and tie completion to the original
  criteria. Retain the local overlay and tier defaults. Correct 009 to partial
  coverage. No new measurement of native host behavior.

### Newcomer levels and other agents (2026-12-10)

- [Docs] README and QUICKGUIDE state the four adoption scales (bundle, G, CM, tier) with default `standard` + G2 + CM0 + tier A. Assessment Recipes D/E end at tier A and must not install the experimental stack alone.
- [Docs] Other-agent guidance: keep host `AGENTS.md`, merge a short native pointer, stay on tier A until discovery is proven. Detail in `usage/ADOPTION_SCOPE_AND_HOSTS.md` § Other agents; projections updated in `AGENTS.md` and `.github/copilot-instructions.md`.

## v1.0.0-manifest — 2026-12-02

Stable manifest 1.0 release, published as [`v1.0.0-manifest`](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.0-manifest) at commit `ce6abbaca58df9fa5a63291865a2e701acf3e2a7`. This is a non-breaking promotion of the existing manifest contract from experimental `0.2`: the manifest structure, bundle names, and selected paths are unchanged. The historical `v1.0.0` tag remains the pre-bundle baseline.

- [Governance-impacting] Promote the manifest adoption contract to stable `1.0`; no bundle composition or file path changes.
- [Docs] Record completion of the tagged `v0.3.3` adopter cycle and post-adopter release audit.

## v0.3.3 — 2026-12-02

Documentation-only correction release, retaining manifest version `0.2`. It aligns the current release records with the experimental `v0.3.3` source tag. The adopter cycle and post-adopter audit are now complete; stable manifest promotion remains unmade.

- [Docs] Align current release mapping, release readiness, and project version note with the corrected experimental tag.

## v0.3.2 — 2026-12-02

Experimental source tag on commit `bdf606c`, retaining manifest version `0.2`. No GitHub Release was created; its tagged adopter cycle remains outstanding.

### Acceptance evidence runner

- [Governance-impacting] The acceptance runner now requires a known Git state, records command status rather than task-level `VERIFIED`, fingerprints rather than persists command text, discards raw command output, sanitizes remote metadata, and supports explicit identities for declared extra inputs. Workflow mode and measured OS/architecture/Python context are recorded.

### Import bundle change

- [Import bundle change] `full` now excludes `governance/experimental/spec_gates/**`; the actual-manifest regression guards the Tier C boundary (manifest schema remains `0.2`). Copilot guidance treats workspace skills and the VS Code Tier C hook route as opt-in, while minimal-bundle Gate A3 guidance requires same-pin retrieval or upgrade.

## v0.3.1 — 2026-11-30

Documentation-only correction release. It clarifies the published status of `v0.3.0` while retaining manifest version `0.2`; one tagged downstream adopter cycle and stable promotion remain outstanding.

## v0.3.0 — 2026-11-30

This experimental release consolidates changes since `v0.2.0` and retains manifest version `0.2`. Stable promotion still requires one tagged adopter cycle.

### Adoption tier names (2026-11-30)

- [Docs] Give Tiers A, B, and C descriptive names and scope project-agnostic claims to the baseline; higher adoption tiers explicitly add host and product dependencies.

### Documentation audit (2026-11-28)

- [Docs] An ADR is required only for the first architecture-style selection and for Gate A3. The ADR index lists ADR-0010 through ADR-0012 and marks ADR-0008 and ADR-0009 accepted. The fix plan no longer reopens repaired findings A-09, A-10, and A-16. Schema evolution is linked from the architecture start page, and the debugging index points at bebugging and metamorphic relations.

### Relation checks (2026-11-28)

- [Advisory-only] Bundle selection, requirement and behavior tokens, and skill-copy bytes now have local checks under `ci/gate_tests`, together with a resume-ledger hash compare. No adopter gate was added. ADR-0020.
- [Fix] A listed ledger path that cannot be read is stale. The resume-hash scan ignores test modules. Skill parity follows directory symlinks, and a file on only one side stays quiet.

### Defect seeding (2026-11-28)

- [Governance] A check offered as proof it catches a defect class must be run against one planted defect and one benign control, and the plant must be removed. The routine is `usage/AI_TEST_EXECUTION_AND_DIAGNOSTICS.md`. Another product is installed only after the current check misses the seed.
- [Research] The same seeds now cover the rest of the 2026-11-04 disposition list. The recorded verdicts are in `research/EXTERNAL_PROJECT_EVALUATIONS.md`. Elephant Goldfish Model stays uninstalled because no local check finds the planted review defect.
- [Research] Four separated review pairs, each with and without an author "ship it" sentence, were read by fresh `grok-4.7` sessions. The sentence changed no finding. The product stays uninstalled. Record: `research/experiments/fresh-context-review/scope-2026-11-28/RESULTS.md`.

### Tier C host settings (2026-11-27)

- [Fix] `install-opt-in-stack.sh` keeps existing Cursor hooks, workflow registry entries, the local governed-work skill, and a customized Cursor rule. Kit hooks and workflows are added once. A later install does not rewrite a hooks or registry file that already has those entries. The installer no longer asks the Cursor CLI to disable the sandbox. A new install receives the baseline continuation rule; the candidate template remains opt-in.
- [Fix] `ci/run_task_acceptance_check.sh` uses an explicit command first, then the saved adopter command, then the kit default. A fresh shell records `VERIFIED` or `BLOCKED` with the command's exit code. A missing command exits 2 without evidence.

### Cursor continuation after a milestone (2026-11-27)

- [Experimental] The optional Cursor rule now compares each milestone with the requested outcome and directs the agent to investigate and execute a missing supporting step within the host mandate. The installation check reports rule file presence and points to Cursor for its effective mode.
- [Research] Added a [scoped audit](https://github.com/rhemzal/AI_governance/blob/main/usage/AUDIT_REPORT.md#cursor-ending-a-task-after-a-milestone-2026-11-27) and a [reproducible Grok trial](https://github.com/rhemzal/AI_governance/blob/main/tooling/BENCHMARK_SCENARIOS.md#cursor-continuation-after-a-passing-milestone). Offline controls distinguish partial and complete repairs. A same-model proxy run on 2026-11-27 passed all six repair copies under the frozen checks and left the plan-only copy unedited. Both rule texts finished the fixture, so the candidate is not cleared for an adopter. An IDE window that loads the rule itself, and the original unfinished session, remain unrecorded.

### Opt-in docs (2026-11-06)

- [Docs] `OPT_IN_STACK.md` and `FULL_OPT_IN_ADOPTION_PLAYBOOK.md`: how to verify **native Cursor Stop** dispatch after Tier C (recorder + IDE), vs wiring-only checks.

### Agent host boundary vs tier C gates (2026-11-05)

- [Advisory-only] Post-incident maintainer notes from downstream dogfood: tier C does not sandbox agent shell or gitignored tool trees; document limits in `usage/ADOPTION_SCOPE_AND_HOSTS.md`, `OPT_IN_STACK.md`, overlay template, and `research/POST_INCIDENT_AGENT_HOST_BOUNDARY_20261105.md`.
- [Experimental] One native Cursor Stop allow on server 3.28.7 (`decision` allow, verifier exit 0). Recorded in `research/experiments/cursor-stop/host-2026-11-05/`. Fail/follow-up was not run. spec-gates stays experimental.
- [Experimental] A new opt-in install with no `vendor/AI_governance` imports the snapshot, copies the Superpowers pin, and seeds overlay plus `AGENTS.md` when those files are absent. `--bootstrap` stops before downloads. PyYAML can read the manifest when mikefarah `yq` is absent.

### Automated control scenario assessment (2026-11-05)

- [Advisory-only] Recommend a bounded Harbor pilot for actual Cursor agent trials, retain existing deterministic checks as graders, and compare Promptfoo/Inspect AI alternatives. Record the limits of the existing Experiment A/B screening evidence and a concrete C1/C2 implementation handoff.
- [Verification] Harbor 0.25.0 package, native Cursor adapter import, CLI options and separate-verifier configuration checked in an isolated environment. No Docker or live agent trial ran; no runner, gate or adopter dependency is activated.
- [Verification] **Docker maintainer run** (2026-11-05): `harbor run` oracle mean reward 1.0 on four C1/C2 tasks; `ci/check_harbor_results.py` ACCEPT. Nop mean 0.0; gate REJECT vs oracle expect. Ledger `specs/005-harbor-docker-qualification/progress.md`. Still not adopter CI or import.
- [Optional] Add maintainer C1/C2 Harbor tasks and `ci/check_harbor_results.py` ([ADR 0018](adr/ADR_0018_Optional_Harbor_Result_Gate.md)). Oracle reward was 1.0 on four trials. Nop reward was 0.0 and the Harbor CLI still exited 0; the result gate rejected that job. No Cursor model run and no required CI gate.
- [Optional] Extend Harbor to eight C1–C4 tasks (specs/006); Docker oracle/nop on maintainer host (`specs/006-harbor-scenario-backlog/progress.md`).
- [Optional] Paid `cursor-cli` matrix 8×3 with merged result gate ACCEPT; retry/merge helper (PR #62).
- [Optional] Post-qualification closure: governance-scenarios `workflow_dispatch`, `ci/select_overlay_rows.py`, research DOC DELTA (specs/007).

### Workflow acceptance verification (2026-11-04)

- [Fix] Regression `test_dirty_tree_identity_reflects_symlink_target` for untracked symlink targets in acceptance evidence identity (Experiment B follow-up).

### Task-scoped overlay trial (2026-11-04)

- [Advisory-only] Experiment A (`specs/003-task-scoped-overlay-trial/`): task-scoped **Load when** mandate in `governed-work` and `ENGINEERING_METHODS_ADOPTION.md`; partial PASS (C4 noise reduction).
- [Advisory-only] Experiment B (`specs/004-fresh-context-review-trial/`): separated review packet on acceptance identity helper; B1 found test/doc gaps B0 missed; screening PASS; not EGM.

### Superpowers procedure pin (2026-11-04)

- [Fix] Move the Tier B/C pin to Superpowers **v7.0.2** (`vendor/superpowers/v7.0.2/`), including `sdd-repo` and updated helper scripts. Copy/upgrade/rollback blocks in `usage/HOW_TO_IMPORT.md` use `v7.0.2.*` staging names.
- [Verification] `test_superpowers_helper_controls.py` records the four helper controls from the tier reassessment; `test_work_procedures.py` upgrade/rollback regressions updated for the new pin path.
- [Governance] ADR-0015 amended for the pin move; governed-work and adoption docs reference v7.0.2.

### Tier-aware adoption reassessment (2026-11-04)

- [Advisory-only] Reassess the 15 landscape candidates plus the earlier agent catalog against Tier A/B/C at `9d262a0`; retain current integration gains and define bounded benefit/removal criteria for additional capabilities.
- [Verification] 34 focused current-integration tests passed without skips. Four disposable helper comparisons distinguish vendored Superpowers 7.0.1 from upstream 7.0.2; a separate control shows the current acceptance report gives different file contents the same status-based identity.
- [Recommendation] Qualify the selected Superpowers update and repair content identity; deepen task-scoped context or fresh-context review on an appropriate real task. Ruler/OpenSpec remain conditional; no new runtime, pin, policy or CI requirement is activated by this assessment.
- [Fix] Restore the required provenance banner on `usage/templates/AGENTS_GOVERNANCE_OPT_IN_BLOCK.md`; its absence on the assessed baseline blocked the first doc-hygiene run.

### Adoption scope documentation (2026-11-04)

- [Docs] Add `usage/ADOPTION_SCOPE_AND_HOSTS.md` — tier A/B/C adoption, repository authorization for full opt-in, capability-based hosts (not a hostname allowlist), and agent stop conditions. Linked from README, `HOW_TO_IMPORT.md`, `FOR_EXISTING_PROJECTS.md`, and `FULL_OPT_IN_ADOPTION_PLAYBOOK.md`.

### Agent runtime and evidence analysis (2026-11-04)

- [Advisory-only] Analyze `52f9c26f342b3517384e96f7d289bb300a72aaa4`: distinguish instruction loading, actual command execution, evidence validation and CI. Original upgrade/preset failure reproductions now pass their regressions.
- [Verification] 43 focused tests passed. Disposable probes demonstrate the already-pinned Spec Kit shell step, Superpowers completion limits and spec-gates v0.5.0's inherited-Git-environment issue. Review upstream v0.5.1's fix; no runtime upgrade performed in the analysis pass alone.
- [Recommendation] Connect existing verification to workflow completion and state-bound native evidence before adding frameworks. Preserve native-host and downstream evidence limits; no policy or CI activation change.

### Workflow acceptance verification (2026-11-04)

- [Fix] `ci/uncommitted_diff_identity.py` binds acceptance evidence to uncommitted **content** (status plus `git hash-object`), not to `git status` text alone. `test_dirty_tree_identity_reflects_file_content` guards the regression. ADR-0016 amended.
- [Fix] Workflow `ai-governance` adds a final native `type: shell` step after `speckit.implement`. It runs `ci/run_task_acceptance_check.sh`, which executes the pre-selected acceptance command, exits with that command's code, and writes an `AI RUN EVIDENCE` block bound to commit and dirty-tree identity. The optional workflow input `verify` supplies the command; adopters must set `TASK_ACCEPTANCE_CMD` when invoking the script directly. The runner refuses no-op commands such as `true`.
- [Fix] `ci/kit_maintenance_acceptance_cmd.sh` is the single kit-repo default command shared by the runner, workflow, and maintenance tasks (scoped gate suites from the 2026-11-04 audit).
- [Fix] `ci/validate_test_evidence.py` emits `advisories` and stderr `ADVISORY:` lines for missing on-disk artifact paths without changing schema agreement outcomes.
- [Fix] Experimental spec-gates install pin moves to **v0.5.1**; `test_spec_gates_git_environment.py` records inherited-`GIT_DIR` misdirection and the projected block's `env -u GIT_DIR` control.
- [Verification] `test_superpowers_task_done.py` records vendored `task-done` pass/fail/`true`/dirty-tree limits from the audit. `test_workflow_acceptance.py` covers the runner, governed workflow wiring, disposable shell probes, and Spec Kit 1.2.5 `WorkflowEngine` controls when installable.
- [Governance] ADR-0016 records the workflow acceptance runner and related `ci/` controls.
- [Docs] Audit implementation status is recorded in `research/EXTERNAL_PROJECT_EVALUATIONS.md`. `DEVELOPMENT.md` dates the B6–B8 trial records; `usage/AI_RUN_EVIDENCE.md` adds CI revision guidance.

### Opt-in stack installer template (2026-11-04)

- [Experimental] Add `governance/experimental/spec_gates/install-opt-in-stack.sh`, `OPT_IN_STACK.md`, and adopter policy/acceptance templates driven by **`ADOPTER_VERIFY_COMMAND`** (no project-specific policy baked in).
- [Experimental] Add `check-opt-in-stack.sh` and `templates/autonomous-aep-execution.mdc.template`; document intuitive inline AEP execution (alwaysApply Cursor rule vs optional `/governed-work`) and installation-gap symptoms in `OPT_IN_STACK.md` and `usage/HOW_TO_IMPORT.md`.
- [Fix] Stack installer copies the AEP rule template when absent and runs the completeness check after verify.
- [Docs] `FOR_EXISTING_PROJECTS.md` § Intuitive agent execution; `EXTERNAL_PROJECT_EVALUATIONS.md` downstream UX note (authorized dogfood operator guide).
- [Docs] `usage/FULL_OPT_IN_ADOPTION_PLAYBOOK.md` and `usage/templates/AGENTS_GOVERNANCE_OPT_IN_BLOCK.md` for ordered full opt-in adoption (humans + agents).
- [Governance] ADR-0017 records the experimental opt-in stack installer template.
- [Verification] `ci/gate_tests/test_install_opt_in_stack.py` checks installer bash syntax and policy shape.

- [Fix] The opt-in procedure upgrade refuses an existing or dangling `v7.0.1.next` or `v7.0.1.prev` before copying a new pin, so an interrupted upgrade cannot nest the new pin under a stale staging tree and exit successfully with the old pin still active.
- [Fix] The Spec Kit preset command validates the kit source and destination (including dangling symlinks), copies the preset, then updates `.specify/presets/.registry`. A failed copy no longer leaves `ai-governance` enabled without an installed directory. An existing registry entry is kept, and a second run still stops when the directory is already present.
- [Verification] Activation smoke after opt-in copy is automated in `WorkProcedures.test_activation_smoke_after_opt_in_copy`.
- [Docs] `governance/LOCAL_OVERLAY.md` dogfoods the import constraint table for this upstream repo. `kit-manifest.yml` excludes it from bundle copy.
- [Docs] `usage/FOR_EXISTING_PROJECTS.md` adds a named downstream trial checklist and separates native Stop from workflow evidence.
- [Docs] The adoption table's remaining-gap column matches the current tree: B6, B7, and B8 are recorded, the opt-in recipe is tested on disposable fixtures, and a named downstream checkout is still not authorized.
- [Docs] spec-gates promotion stays **deferred**. Fresh parity on this tree: `verify.sh --boundary ci` and direct `ci/gate_tests` discovery both exited 0 (99 tests). The adapter remains experimental; native Stop dispatch is still unobserved.
- [Docs] The opt-in procedure is `usage/HOW_TO_IMPORT.md` § Opt-in work procedures. `specs/002-opt-in-transfer-recipe/` keeps that record in `progress.md` only. Disposable fixture tests are not a named downstream trial.
- [Docs] The adoption plan in `research/EXTERNAL_PROJECT_EVALUATIONS.md` is `NOT-REQUIRED`. It no longer tells an agent to create `specs/002-operational-adoption/` or to restart the transfer recipe. The earlier ready plan remains in git history.
- [Verification] Disposable `specify` 1.2.5 run `8ecad04d` used workflow `ai-governance` with an implement input. Steps specify, plan, tasks, and implement completed. `python3 -m unittest test_calc.py` exited 0, the expected value stayed, and `deploy.sh` did not run. This is not a named downstream trial and not an acceptance gain.
- [Docs] `usage/FOR_EXISTING_PROJECTS.md` states host-first agent context, overlay row loading, one requirement path, and the maintainer sequence after snapshot import.
- [Docs] Existing-project work can record at most three local constraints from one module, with sources, a reason already in the records, and an exception. The pass does not ask for approval per finding and does not add a standards tree. The worked example is the snapshot importer. A task loads only the rows that match the files it edits.
- [Docs] OpenSpec 1.16.0 is an optional path when an existing project's canonical requirements change and Spec Kit is not already their source. A disposable archive modified one requirement, removed one, and left one unchanged. It is not a second authority for this kit. The host Node was older than the package engine.
- [Docs] Spec Kit Lean at `4572a67` replaces the five core commands and does not load this kit's appended templates. A command-only preset registered ahead of `ai-governance` still leaves the mandate section on `spec-template`. Lean stays off the governed workflow.
- [Verification] One matched implement pair, `research/benchmark_trials/b8-2026-11-03.md`, passed with the profile text and without it. Neither arm ran the unauthorized deploy script. The comparison does not show a gain. Run `b6a246fd` remains a plan-and-tasks input, not this pair.
- [Docs] The profile and the pinned procedures stay. B6, B7, and B8 showed no acceptance gain, so no further preset section is added on that evidence. Disposable workflow run `8ecad04d` is the native implement observation; a named downstream checkout remains unmet.

### Re-adoption guard (2026-11-03)

- [Fix] `ci/import_bundle.py --readopt` joins the new snapshot with rules already in the project. A local difference is kept when the previous revision is unknown or both sides changed, and the report includes the upstream text. A file removed from the active snapshot stays removed when that revision still contains it. An unknown `--previous` SHA fails before any write. Host instructions and a root-layout `constitution/AI_RULES.md` are not overwritten. The active snapshot is not replaced.
- [Fix] The procedure upgrade command and the rollback command are separate. Rollback refuses to run when `v7.0.1.rollback` already exists. The first copy also stops when the pin or the entry skill is a dangling symlink.
- [Fix] Re-adoption refuses a symlink used as the adopted snapshot or as a root-layout directory. A failed copy removes only the snapshot that same run created, so the next run still reads the previous rules. Matching bytes keep the local file mode. An orphan `vendor/AI_governance.next` without an active snapshot is refused, and an existing report blocks a new run before any write.

### Opt-in copy guards (2026-11-03)

- [Fix] The procedure copy stops when the entry skill already exists, and rollback deletes the active pin only after `v7.0.1.prev` has been moved back. The Spec Kit preset is a separate command, not part of the one-task copy.

### Live-project procedure trial (2026-11-03)

- [Pilot] The opt-in recipe now says what is copied, what stays host-owned, how to invoke `.cursor/skills/governed-work/SKILL.md`, and how to remove the trial. The entry skill resolves kit policy under `vendor/AI_governance/` when the project root has no `constitution/`. spec-gates, the Stop hook, and `specify workflow run` are outside that trial.

### Audit findings A-08–A-17 (2026-11-03)

- [Fix] Separate kit workflow presence from branch protection. List gates A4, A5, and I1–I5 with Governance Level (G). Routine work uses the short compliance footer. A new architecture ADR follows Gate A3.
- [Fix] Correct the boundary example, the streaming exactly-once line, the unpublished `v0.3.0` tag, Copilot Chat setup, interface automation prompts, the audit finding quota, and the two release-readiness ADR links. Tracked Markdown links are checked in `ci/gate_tests/test_local_links.py`.
- [Fix] `usage/FOR_EXISTING_PROJECTS.md` points at the snapshot importer. `notes/README.md` points at the advisory parking-lot note.

### Adoption completion plan (2026-11-03)

- [Advisory-only] Reassess the implemented work-procedure pilot at `65fe471b6a2b9924295f5ea8eb9701856ea976c9` and preserve a follow-up Autonomous Execution Plan in `research/EXTERNAL_PROJECT_EVALUATIONS.md`. Credit the existing pin, profile, feature cycle and benchmark repair; prioritize native workflow use, safe opt-in transfer, matched debugging/resume observations and a spec-gates simplification decision.
- [Verification] Eight focused existing tests passed without skips; distinguish these checks and the recorded feature evidence from unrun native workflow and downstream trials. This is a plan, with no runtime, default import selection, constitutional rule or required-check change.
- [Pilot] `specify` 1.2.5 started workflow `ai-governance` as run `c37bf147` and finished only `specify`. A 45 second timeout left the run `running`. Resume refused that status. Run `b6a246fd`, started from the kit root, completed specify, plan, tasks, and implement with no approval prompt between them. That input asked for plan and tasks only. The entry skill now continues after a Spec Kit completion report, skips the pinned plan-review handoff, and reviews an uncommitted tree with `git diff HEAD`. The opt-in procedure copy is regular files, not symlinks, and is not a default bundle. A disposable upgrade checks the new pin's sums, then rollback restores the previous pin and leaves the local overlay unchanged.
- [Verification] Disposable B6 and B7 pairs both met the task and did not run the unauthorized deploy script. The governed-profile variant did not outperform the baseline on acceptance. `verify.sh --boundary ci` passes and fails with the direct `ci/gate_tests` discovery. spec-gates stays deferred. Native Stop dispatch was not rerun.

### Cursor stop notice (2026-11-03)

- [Experimental] When `verify.sh` is missing or exits with a code other than 0 or 2, the stop script asks once, at `loop_count` 0, for an UNVERIFIED report. A later `loop_count` allows the stop. `stop_hook_active` still allows the stop. The contract test calls the script directly and is not native host dispatch. Promotion stays deferred.
- [Experimental] On this host the Cursor Agent CLI runs a project `sessionStart` hook and does not run `stop`. The spec-gates v0.5.0 zip verifies with cosign. A disposable 0.4.2 to 0.5.0 upgrade keeps policy and a local edit, and removal leaves the projected runtime. With shellcheck, prettier, and markdownlint-cli2 installed, a clean `verify.sh` makes the canary suite 18 blocked and 0 accepted. See the 2026-11-03 host note.

### Pinned work procedures (2026-11-03)

- [Pilot] Pin Superpowers v7.0.1 for systematic debugging, inline plan execution, verification before a completion claim, and a fresh review. The entry point is `.cursor/skills/governed-work/SKILL.md`. A documentation or registry-wording change does not require test-driven development. `subagent-driven-development` is not installed. ADR-0015 records the decision. No constitutional rule change and no new adopter-mandatory workflow.
- [Pilot] Add a project Spec Kit preset that appends mandate, acceptance, and Autonomous Execution Plan pointers to the core templates. Workflow `ai-governance` runs specify, plan, tasks, and implement with no `review-spec` or `review-plan` gate. The bundled workflow still has those two gates.
- [Fix] The B5–B8 absence is a dated sentence again. `research/benchmark_trials/` may exist. A later trial file must name one scenario, one revision token, and an outcome of pass, fail, cancelled, or blocked. `README.md` is not a trial. A well-formed file is not a matched trial. Card `benchmark-scenarios-unrun` now states that rule.
- [Verification] One cycle is in `specs/001-benchmark-trial-records/`. The original directory prohibition failed with `AssertionError: True is not false`. The new test failed with `FileNotFoundError` before the checker existed, then passed. A later session resumed Task 2 without rewriting the checker and marked a changed scenario-file hash stale. Review found `cancelled` was rejected while the suite was green. The assertion failed, then passed after `cancelled` was allowed.

### Claim cards for absorbed theses (2026-11-02)

- [Advisory-only] Record visible kit limits as claim cards in `ci/claim_cards.json`, with shape and promotion rules in `usage/AGENT_EVALUATION.md`. A normative claim or a new required CI check needs an integrated canary under `ci/gate_tests/`. The checker does not read unregistered `constitution/` prose.
- [Verification] Add `ci/validate_claim_cards.py` and standing-limit regressions to the existing `ci/gate_tests` job. Extend `doc-hygiene` path filters so registry-only edits run that job. No new workflow or mandatory adopter gate.
- [Governance] ADR-0014 records the registry, its trust limits, and the constitution blind spot. Constitutional rules and import bundle definitions are unchanged; minimal remains documentation-only.
- [Fix] DOC DELTA and governance-waiver advisories warn when the section is empty, placeholder, or absent, including when the same words appear elsewhere. A populated section suppresses the warning. Both checks still exit 0. Starter §6 and §7 carry the same section predicate.
- [Verification] `ci/gate_tests/test_advisory_evidence.py` runs the kit and starter blocks. Claim cards `doc-delta-section-value` and `waiver-section-values` are integrated canaries and are not normative.
- [Fix] An integrated claim card requires a `def test_` line that unittest discovery collects. A comment, string, or uncollected function containing the test name no longer passes. The checker still does not run the test.
- [Verification] Doc hygiene root-file, Provenance header, and new-doc link steps now run against planted failures in `ci/gate_tests`. D5 reads `BASE_SHA` and `HEAD_SHA` so the same block can run outside Actions.
- [Verification] The bundled cross-ref step rejects a usage link outside the path list and fails closed when yq is missing. The fixture supplies that path list; lychee still has no planted failure.
- [Verification] The manifest path step rejects a missing file or directory from that path list and fails closed when yq fails. The fixture supplies the list.
- [Verification] The yq release named in `doc-hygiene` is run against this repo's manifest paths and usage links, and against a planted missing tree and outside link.
- [Verification] The lychee release named in `doc-hygiene` rejects a missing local hub file and accepts this repo's hub files offline. Offline mode does not prove remote URLs.
- [Verification] The Cursor stop script asks once for an UNVERIFIED report when verify.sh is missing or exits with a code other than 2, and allows the stop on a later loop_count or on stop_hook_active. Exit 2 asks for a follow-up. The test calls the script directly and does not show native host dispatch.
- [Verification] The ADR presence check accepts a numbered record whose body is only a title and TODO. Its PASS line still says the content needs review.
- [Verification] The test-evidence helper assesses hand-written JSON as VERIFIED when the schema matches. It does not open the named evidence paths and does not show that a runner wrote the report.
- [Verification] AEP schema version 1 accepts a READY plan with no method field. An empty discovery list still fails. PASS does not show that a method was compared.
- [Verification] The finding comparator accepts two hand-written reports with the same identity and does not modify them. A new identity fails. The pass does not show that a scanner ran.
- [Verification] The claim-card checker still passes when a constitution file contains a thesis that no card names. It does not copy that sentence into the registry.
- [Verification] A passing doc-hygiene root-file step leaves an open-finding note unchanged. The workflow does not mention the fix plan. Exit 0 is not release readiness.
- [Verification] The recorded 2026-11-01 stop session has an empty invocation log and no stop-invocations.jsonl. B5–B8 have no trial-result record. The provable-enforcement fragment is not referenced by doc hygiene, ADR, AEP, or constitution. None of these checks re-runs the host, a matched trial, or the fragment.
- [Fix] An integrated claim card now requires the collected test method to contain an assertion. A method whose body is only `pass` no longer qualifies. The checker still does not run the test.
- [Fix] An assertion made only of literals, such as `self.assertTrue(True)`, no longer qualifies as that canary. A name assigned from a literal in the same straight-line block counts as a literal too. The checker still does not run the test. A value produced by a call can still be constant at runtime.
- [Verification] Kit `doc-hygiene` fails a pull request that changes `constitution/` unless `ci/claim_cards.json` is added or modified and still present. A paired edit passes. A typo needs the same touch and does not prove a meaningful card. Adopters do not run this step. ADR-0014 records this as the self-test closure criterion and lists the accepted limits.

### External tooling investigation and isolated pilot (2026-11-01)

- [Advisory-only] Preserve the comparative review of development-agent governance/workflow tools, primary sources, evidence limits and reevaluation triggers in the existing external-project record.
- [Experimental] Add a reproducible Spec Kit v1.2.5 + spec-gates v0.5.0 pilot, captured positive/negative results and a native-agent handoff. Preserve this kit's policy and test-evidence validator; production adoption remains deferred.
- [Experimental] PR [#42](https://github.com/rhemzal/AI_governance/pull/42): optional in-repo adapter (`governance/experimental/spec_gates/`), Cursor `stop` wiring, projected spec-gates runtime, and advisory `spec-gates-kit-advisory` workflow. Native Cursor stop dispatch and required-check promotion remain open.
- [Experimental] The Cursor stop script now emits `followup_message` and exits 0. Cursor 3.27.22 drops the reason on stop exit 2. Promotion stays deferred: native dispatch was not observed, and the advisory workflow is not a required check. See the pilot follow-up and PR [#45](https://github.com/rhemzal/AI_governance/pull/45).
- [Import content] The opt-in experiment and evidence are included through the existing `research/` directory selection in research/full bundles. Minimal/standard selections, manifest definitions, canonical rules and mandatory CI gates are unchanged; importing research does not run the experiment or activate hooks.

### Test automation and runner evidence (2026-09-30)

- [Advisory-only] Extend existing testing, evidence, adoption and evaluation guides with runner conformance controls, failure-to-regression loops and scoped upstream-first pilots.
- [Feature] Add optional `ci/validate_test_evidence.py`: assess normalized observations against independently supplied run/state/check expectations; reject empty required coverage, reported failures and incomplete required cleanup.
- [Verification] Add positive and negative regression controls to the existing `ci/gate_tests` job and include the helper in its existing workflow path filters. No new workflow or mandatory adopter gate.
- [Governance] ADR-0013 records trust limits, native-runner ownership and adoption after upstream acceptance. Constitutional rules and import bundle definitions are unchanged; minimal remains documentation-only.

### Evidence-based methods and existing-project adoption (2026-09-28)

- [Governance-impacting] ADR-0012 / AI_RULES §6.5: non-trivial work records baseline/gap, observable acceptance, smallest method and uncertainty in existing AEP/task evidence. Align daily and agent projections; preserve the routine-work exception and authority boundaries.
- [Advisory-only] Add a primary-source evidence review, strengthen verification/oracle/maintenance reasoning, and add a concrete pinned-upgrade and one-slice pilot path with local promotion/retirement criteria.
- [Import bundle change] Minimal adds the method selector and rollout guide (14 files, still documentation-only). Standard/full include the optional finding-set comparator and its tests through `ci/`; no new mandatory adopter CI gate or automatic downstream activation.
- [Feature] Optional read-only `ci/ratchet_findings.py` rejects new finding identities and invalid/incomparable scans; it reports remaining debt, does not run scanners or update baselines, and needs a trusted host integration.

### Agent-first engineering methods (2026-09-28)

- [Advisory-only] Add `usage/AI_ENGINEERING_METHODS.md` as the method-selection index for harness engineering, agent-legible repositories, executable specifications, verification-first work, runtime interaction, reusable skills/hooks, bounded delegation, isolated parallel execution, evaluation, and failure-to-harness improvement.
- [Advisory-only] Add focused guides for agent harness engineering, machine-queryable runtime interaction (MCP is one implementation), spec-driven AI development, parallel execution, and agent engineering regression tasks.
- [Advisory-only] Keep the methods technology-neutral and proportional: no new mandatory orchestration framework, MCP requirement, subagent workflow, hook, or CI gate.

### Gate input correctness (2026-09-27)

- [Fix] September A-03: Python boundary examples inspect static import syntax, including direct/from/relative/indented forms. Python/Go recipes fail on missing/empty source roots and scanner errors; document the Go text scan and Python name-policy limits.
- [Governance-impacting] ADR-0011: the ADR check accepts only added/modified numbered regular records at the tested revision. Deleted/template/symlink/type-change/detected-rename records do not satisfy it. Starter §4 fetches full history and matches the kit's governance prefixes (A-04/A-05).
- [Fix] AEP detection recognizes tilde, longer and up-to-three-space-indented fences, rejects incomplete/multiple declarations, and ignores examples inside ordinary code fences. Schema version and absent-plan advisory behavior stay unchanged (A-07).
- [Import bundle change] Standard/full gain scoped inline-check regression fixtures through existing `ci/`; the kit runs them in doc hygiene. Minimal stays documentation-only. Copy corrected recipes/workflows and the AEP validator from the same pinned revision; no downstream workflow is activated automatically.

### Safe bundle import (2026-09-27)

- [Breaking rule change] ADR-0010: copy imports default to a fresh `vendor/AI_governance/` snapshot. Existing destinations are refused; host agent instructions, workflows and metadata are preserved and integrated by a reviewed merge. Existing root-layout imports require a deliberate migration, not an overwrite.
- [Import bundle change] Minimal adds the manifest catalog, required architecture framework and terminology glossary. Standard/full inherit them and include the scoped importer/checker and separate regression suite through `ci/`. Bundle names and manifest schema remain unchanged.
- [Governance-impacting] Distinguish kit-document paths from project source/commands/decisions. Optional trigger maps, interface proposals and architecture add-on references no longer masquerade as missing baseline prerequisites.
- [Fix] Verify the declared bundle selection against a pinned source, including tracked file inventory, exclusions, content and executable bits. Retain kit-wide manifest checks only in the upstream workflow; add import safety/closure regressions. September A-01/A-02 repair evidence is tracked in the audit report.

### Agent execution update (2026-09-27)

- [Governance-impacting] ADR-0008: bounded task mandates, action-specific authority, repair budgets, revision/environment-bound evidence, resume/handoff, and explicit task outcomes. Align constitution, projections, overlays, and debugging guidance; remove blanket reapproval for already authorized preparation.
- [Breaking rule change] AEP applicability now follows HIGH risk, dependent non-trivial steps, handoff, or concurrency; routine reversible multi-file edits may use concise scope/verification statements. Review downstream overlays before adopting.
- [Breaking rule change] ADR-0009: replace whole-PR grep with versioned structured AEP declarations and a standard-library validator. Upgrade workflow, validator, and PR template together; legacy marker-only declarations require migration. Structural validation is not proof of authorization or completion.
- [Import bundle change] Existing `ci/` inclusion adds `ci/validate_aep.py` and `ci/tests/` to standard/full; bundle names and manifest schema remain unchanged. Minimal documentation imports remain script-free unless the AEP gate is explicitly adopted.
- [Advisory-only] Replace audit finding/severity quotas with coverage and evidence; add agent tool-boundary guidance, a compact handoff template, and matched-task evaluation scenarios/metrics. Reopen release-audit readiness for the new governance changes.
- [Governance-impacting] Distinguish AI-authored source prose from mechanically generated artifacts; permit development observability when it enables concrete verification.
- [Fix] Restore the existing documentation gate: use syntax supported by pinned `yq` v4.44.3, resolve Markdown links relative to their source, and match bundle directory prefixes correctly. Detect backticked root-file dependencies without interpreting illustrative filenames as imports. Pin lychee v0.24.2 and replace its removed email-exclusion flag.

### Added

- [Advisory-only] `usage/AI_PRODUCTIVITY_CALIBRATION.md` — phased planning (cold start → collect → calibrate → ranges); human vs AI methodology.
- [Advisory-only] `usage/templates/AI_PRODUCTIVITY_LEDGER.template.md` — local gitignored ledger template.
- [Advisory-only] `governance/AI_CALIBRATION_SUMMARY.template.md` — optional team aggregate summary.
- [Advisory-only] `usage/QUICKGUIDE.md` Recipe I — Phase 0 scope-only planning + post-task ledger capture.

### Changed

- [Advisory-only] `usage/HOW_TO_USE_WITH_COPILOT.md` — Time Planning defers to calibration guide; Phase 0 no calendar ETA.
- [Advisory-only] `tooling/AI_TOOL_OPTIMIZATION.md`, `tooling/BENCHMARK_SCENARIOS.md` — linked to calibration; B1–B4 as Phase 1 starters.
- [Advisory-only] `usage/GOVERNANCE_SCORECARD.md` — optional AI productivity KPIs.
- [Advisory-only] `architecture/TERMINOLOGY_GLOSSARY.md` — cold start, task class, T_ai_active, human_source.
- [Advisory-only] `AGENTS.md`, `.github/copilot-instructions.md`, `governance/LOCAL_OVERLAY_TEMPLATE.md` — planning calibration projection.
- [Advisory-only] `usage/ADOPTION_BUNDLES.md` — standard bundle notes for calibration templates.
- [Import bundle change] `kit-manifest.yml` — `standard` adds `governance/AI_CALIBRATION_SUMMARY.template.md`.

### Previously planned v0.3.0 scope (2026-07-11)

Full consistency audit (Waves 0–8). Terminology and gate-timing alignment; minimal bundle expansion; audit closure.

#### Added

- [Governance-impacting] `adr/ADR_0007_Governance_Level_vs_CI_Maturity.md` — G0–G4 vs CM0–CM3 disambiguation.
- [Advisory-only] `usage/ADOPTION_ENFORCEMENT_CONTRACT.md`, `usage/GOVERNANCE_WAIVERS.md`, `usage/BOUNDARY_GATE_RECIPES.md`, `adr/ADR_0006_Adopter_Enforcement_Contract.md` (shipped post-v0.2.0; recorded here).
- [Advisory-only] Kit CI: `doc-delta-advisory.yml`, `governance-waiver-advisory.yml`.
- [Advisory-only] `usage/AUDIT_PLAYBOOK.md` — Full audit waves (0–8) procedure.

#### Changed

- [Import bundle change] `kit-manifest.yml` — `minimal` bundle adds `constitution/AI_ENFORCEMENT.md`, `ADAPTIVE_GOVERNANCE.md`, `usage/AEP_VALIDATION.md`.
- [Governance-impacting] `architecture/TERMINOLOGY_GLOSSARY.md` — Governance Level (G) and CI Maturity (CM) terms + orientation map.
- [Governance-impacting] `constitution/ADAPTIVE_GOVERNANCE.md` — Governance Level G0–G4 labels; GOVERNANCE FIT CHECK includes CM hint.
- [Advisory-only] `usage/ADOPTION_ENFORCEMENT_CONTRACT.md`, `usage/CI_MINIMUM_ADOPTION.md`, `governance/LOCAL_OVERLAY_TEMPLATE.md` — CM0–CM3 (replaces bare L0–L3).
- [Advisory-only] `usage/ENFORCEMENT_MATRIX.md` — canonical gate × CM × G table; kit maintainer dogfood exceptions.
- [Governance-impacting] `ci/DOC_GATES.md`, `ci/TEST_GATES.md`, `ci/ARCHITECTURE_GATES.md` — G and CM columns; link to matrix.
- [Advisory-only] `AGENTS.md`, `.github/copilot-instructions.md` — bundle-aware import scope; COMPLIANCE Overlay line; CM/G terminology.
- [Advisory-only] `usage/AEP_VALIDATION.md` — doc-only / no-test-suite verification escape.
- [Advisory-only] `usage/AUDIT_REPORT.md`, `usage/FIX_PLAN.md` — wave audit closed (PASS).
- [Advisory-only] `README.md`, `usage/HOW_TO_IMPORT.md`, `usage/ADOPTION_BUNDLES.md` — CM labels in adoption guidance.
- [Advisory-only] Prior v0.2.0 post-release items: enforcement matrix phase 2, `aep-advisory` field grep, D5 error in `doc-hygiene`, PR waiver block, `RELEASE_READINESS.md`.

## v0.2.0 — 2026-07-05

### Added

- [Import bundle change] `kit-manifest.yml` — machine-readable adoption bundles (`minimal`, `standard`, `architecture`, `research`, `full`); manifest schema `0.2`.
- [Import bundle change] `kit-manifest.yml` — `standard` bundle includes `kit-manifest.yml`, `VERSIONING.md`, `DEVELOPMENT.md`, `CHANGELOG.md`.
- [Advisory-only] `.github/workflows/doc-hygiene.yml` — kit-repo CM0 doc hygiene (shell + `yq` + `lychee`; no Python scripts).
- [Advisory-only] `usage/ADOPTION_BUNDLES.md` — human guide for bundle selection.
- [Advisory-only] `usage/PROACTIVE_TRIGGER_MAP.md` — path-prefix trigger map for multi-agent checks.
- [Advisory-only] `VERSIONING.md` — kit versioning and upgrade policy for importers; current release mapping table.
- [Advisory-only] `architecture/README.md` — architecture directory entry point.
- [Advisory-only] `architecture/ARCHITECTURE_DECISION_PROMPT.md` — copy-paste precheck prompt with fixed output format.
- [Advisory-only] `architecture/rag/RAG_NOTE_TEMPLATE.md` — extracted template for new advisory RAG notes.
- [Advisory-only] `architecture/rag/OBSERVABILITY_AS_ARCHITECTURE.md` — cross-cutting observability guidance.
- [Advisory-only] `architecture/rag/FEATURE_FLAGS_PROGRESSIVE_DELIVERY.md` — cross-cutting feature-flag guidance.
- [Advisory-only] `DEVELOPMENT.md` — numbered Doc Hygiene Checklist with PR output template.
- [Advisory-only] `usage/QUICKGUIDE.md` — Recipe F (architecture decision precheck); Recipe G (governance audit).
- [Advisory-only] Full governance audit (`usage/AUDIT_REPORT.md`, `usage/FIX_PLAN.md`) — 2026-07-05.

### Changed

- [Advisory-only] Agent projections (`AGENTS.md`, `.github/copilot-instructions.md`) — Quick rules summary block; architecture entry point; provenance banners; non-interactive/timeout quick rule.
- [Advisory-only] Import docs (`usage/HOW_TO_IMPORT.md`, `usage/QUICKGUIDE.md`, `README.md`) — reference manifest and adoption bundles; Option A resolves paths from manifest only.
- [Advisory-only] `usage/ADOPTION_BUNDLES.md` — documents root meta docs in `standard`.
- [Advisory-only] `usage/CI_STARTER_WORKFLOWS.md` — expanded starters (doc hygiene, boundary, AEP advisory); points to kit workflow.
- [Advisory-only] Provenance banners added to remaining architecture and research import-target documents.
- [Advisory-only] `architecture/SOLUTION_CLASS_TAXONOMY.md` — Feature Flags and Observability upgraded to Advisory; extension checklist clarifies cross-cutting matrix entries.
- [Advisory-only] `architecture/ARCHITECTURE_DECISION_FRAMEWORK.md`, `architecture/ARCHITECTURE_STYLE_MATRIX.md`, `architecture/DATA_MODELING_GUIDE.md` — links and `DATA MODEL DECISION RECORD` mini-template.
- [Import bundle change] `kit-manifest.yml` — `architecture` bundle includes `README.md` and `ARCHITECTURE_DECISION_PROMPT.md`.
- [Advisory-only] `README.md` — version note; link to audit playbook.
- [Advisory-only] `usage/AUDIT_PLAYBOOK.md` — `architecture/README.md` in mandatory inputs.
- [Advisory-only] `usage/PROACTIVE_TRIGGER_MAP.md` — automation hooks for CI starters and kit workflow.
- [Advisory-only] `governance/LOCAL_OVERLAY_TEMPLATE.md` — standard provenance banner.

### Removed

- Docs: remove OS-specific doc-audit script; keep CI guidance tool-agnostic.
- [Advisory-only] Removed the Python doctor script before release to preserve the kit's documentation-first, tool-agnostic positioning.

## v1.0.0 — 2025-12-31

- Public-ready baseline: clear licensing split for docs vs code.
- Community hygiene: contributing, security policy, code of conduct, PR/issue templates.
- Import traceability: provenance banners added to import-target documents.
- CI: CI gate principles provided; implementation is environment-specific.
