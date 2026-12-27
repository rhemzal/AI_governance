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
- Task R1-01: complete pending commit

## Status

- Task R1-01: verified, commit next
- Task A-55: pending
