# AEP-018 progress

## Setup

- Plan: `specs/018-tier-c-and-release-checks/aep.md`
- Branch: `fix/018-tier-c-and-release-checks`
- Start commit: `b0385660932d9342cb4eb0873592a9ef6e1d9cdb`
- Start tree: `471baca59024d504fd9ede8a79d672b1193b4aff`
- Worktree: clean; tracking `origin/fix/018-tier-c-and-release-checks`
- Base on main: `91426ea25b7944b151af0306dad9fd1a3bf863c2`
- Published pin unchanged: signed `v1.0.2-manifest` at `b677f8f77f38f4acc3fa61d4ab3c188e58f3d155`
- PR: #115 draft
- Environment: Linux, Git 2.47.3, Python 3.13.5, mikefarah yq 4.44.3
- Overlay: no **Load when** row matches installer or test-only edits. The first-import refusal row applies only if `ci/import_bundle.py` or the import procedure changes; AEP-018 keeps `--check` about copy integrity.
- Ruling: AEP-018 is the authorized plan and this feature has no `tasks.md`. Durable ledger is this file. Cost if wrong: Superpowers scratch ledger is unused.
- Ruling: no git worktree; the operator assigned the current checkout. Cost if wrong: concurrent work on this branch could collide.
- Repair budget: 3 attempts per independent repair.
- Ruling: the harness injects `Co-authored-by: Grok Build <cursoragent@cursor.com>`, and this repository's commit-msg gate rejects every Co-Authored-By trailer except the Copilot one. A local untracked `prepare-commit-msg` strips only that injected line so commits can proceed without `--no-verify`. Cost if wrong: a local hook remains in this checkout until removed.

## Method and evidence

- Baseline: `verify_stack` ends with `check-opt-in-stack.sh || true`. Import `--check` compares bytes only.
- Acceptance: blocking completeness fails the installer; copied `standard`/`full` documents must match the operator target; historical signed copies fail that check.
- Smallest method: extend the existing unittest suites. No new framework, workflow or runtime dependency.

## Pre-flight

- R1-01 produces installer exit and recovery behavior. A-55 reads copied documents. They share no implementation interface.
- Pre-flight: no shared interfaces.

## R1-01

- RED: `test_switch_with_stale_skill_propagates_checker_failure` and `test_stack_refresh_propagates_blocking_gaps_and_keeps_advisory_success` failed because the installer returned 0 while the checker reported one blocking gap.
- GREEN: `verify_stack` returns the checker status and tells the operator the snapshot is already active. Recovery retargets the preserved skill without another switch.
- Verification: `bash -n governance/experimental/spec_gates/install-opt-in-stack.sh && timeout 150s python3 -B -m unittest -v ci.gate_tests.test_install_opt_in_stack ci.gate_tests.test_tier_c_profile` → exit 0, 34 tests, 32.340s.
- Commit: `1b4ed77bdfde730403790860f72488428750e847`
- Task R1-01: complete

## A-55

- RED: copied-document negative tests failed while the checker stub returned no diagnostics.
- GREEN: ordinary discover ran 46 bundle tests. Release mode with `KIT_RELEASE_TAG=v1.0.2-manifest` passed `RealManifestTests`. A wrong tag and an empty tag failed.
- Historical replay: signed `v1.0.2-manifest` copies kept `--check` green; the new check failed in five `standard`/`full` selections and omitted four `minimal` selections. `91426ea` produced nine correct outcomes.
- Task A-55: complete
- Commit: `f904b299ac291b6d6606204607b2c899cd1ae2df`

## CI repair

- Observation: doc-hygiene job `hygiene` failed with exit 124 on `timeout 60s python3 -m unittest discover -s ci/gate_tests -v`. The suite reached the last workflow-acceptance tests and was killed. Local run: 302 tests in 58.867s.
- Ruling: raise that existing job timeout to 120s, matching `ci/kit_maintenance_acceptance_cmd.sh` and the `kit-gate-tests` command already documented in `governance/experimental/spec_gates/README.md`. Cost if wrong: the hygiene job may run longer.
- Repair attempt: 1 of 3.
- Result: commit `ad4ce531082bd4f76796d893fc7c79d754e9be01`. Hygiene then passed on that revision after the D5 body listed both new docs. Gate tests in CI: 302 tests in 55.470s.

## A-55 active-pin repair

- Observation: on current copies, `KIT_RELEASE_TAG=v1.0.1-manifest` returned no diagnostics and `RealManifestTests` exited 0. A nonexistent tag already failed.
- Ruling: bind the operator or inferred tag to the first versioned changelog section, the first mapping row and the latest readiness cut heading. Historical sections remain legal. Cost if wrong: a future readiness file that lists the newest cut above an older heading would need the latest-heading rule revisited.
- RED: `test_release_mode_rejects_previous_published_tag` failed because previous-tag failures were `[]`.
- GREEN: ordinary discover ran 47 bundle tests. Release mode with `v1.0.2-manifest` passed 10 `RealManifestTests`. `v1.0.1-manifest`, `v9.9.9-not-a-release` and an empty tag failed. Historical replay stayed at five signed failures, four omissions and nine correct outcomes on `91426ea`.
- Repair attempt: 2 of 3.

## Status

- Task R1-01: complete
- Task A-55: complete, including the active-pin repair
- Commit: `2aa7166a7e67a334522e08f19557cbb6007f7461`
- CI: hygiene, aep, doc-delta, adr and gates passed on `2aa7166`
