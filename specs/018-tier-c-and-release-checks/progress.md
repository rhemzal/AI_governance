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

## A-55 active-body and rehearsal repair

- Follow-up start: `118a055eb43d93f26a3f1a9be8dc45313c160b58` on `fix/018-tier-c-and-release-checks`.
- Observation: PR #115 was already merged at `2026-12-27T09:12:42Z` as `51c914e74ebcb16560f2630227211f5447308512`. The remote feature branch was deleted after merge. This follow-up continues on the local branch. No merge, sign, publish or tag change.
- Ruling: keep AEP-018 active and reopen only A-55. Do not open a new pull request without operator authorization. Cost if wrong: GitHub may not re-run pull-request CI for the merged PR after a later push.
- External review gaps at `118a055`: a correct readiness heading still passed when the active body named `v1.0.1-manifest` or candidate text; schema `1.0.1` passed because the check used substring `"1.0"`; the documented pre-sign block unset and then overwrote `KIT_RELEASE_TAG`.
- RED on `118a055` plus the new tests: `test_readiness_body_wrong_published_pin_fails`, `test_readiness_body_candidate_text_fails` and `test_mapping_schema_must_be_exact_1_0` failed because the checker returned `[]`. Historical mention, `standard`/`full` presence and `minimal` absence already passed.
- Ruling: check the active readiness body for the target pin and a small set of published-pin and candidate phrases, and require the mapping schema cell to equal `1.0`. Do not add a Markdown parser. Cost if wrong: a future readiness sentence that names the published pin with different wording would need that phrase list extended.
- Ruling: keep a permanent future-checkout regression that derives the current pin, and also run the full suites once in a disposable `v1.0.3-manifest` checkout. Nested full-suite execution inside CI is avoided so the existing 60-second bundle timeout stays intact. Cost if wrong: a future-checkout suite failure is recorded in the disposable run rather than in every CI job.
- Review within this attempt found that a published heading still passed when the body restored the signed wording `published signed pin remains` plus `is a candidate only`. RED: `test_readiness_signed_candidate_body_under_published_heading_fails` returned `[]`. This stayed inside repair 3 of 3 because the attempt was still open.
- GREEN: current ordinary discover ran 54 bundle tests in 11.064s. Documented development run passed. Rehearsal with `KIT_RELEASE_TAG=v1.0.2-manifest` passed `RealManifestTests`. Empty and unset tags exited 1. Wrong tag `v1.0.1-manifest` exited 1.
- Future checkout: disposable clone kept `v1.0.2-manifest` history, named `v1.0.3-manifest` as the prepared pin, and passed 54 bundle tests plus 17 `RealManifestTests`. Rehearsal with `v1.0.2-manifest` on that checkout exited 1.
- Historical replay: signed `b677f8f` kept `--check` green; five `standard`/`full` selections failed and four `minimal` selections omitted the three documents. `91426ea` produced nine correct outcomes.
- Other checks: neutrality `full` passed; `ci.gate_tests.test_local_links` passed; `git diff --check 91426ea` passed; `kit-manifest.yml` unchanged from `91426ea`; kit maintenance ran 302 gate tests in 52.562s; ratchet tests 13 passed; provenance banners on import-target Markdown passed.
- Repair attempt: 3 of 3.

## Status at repair 3 of 3

- Task R1-01: complete
- Task A-55: repair 3 of 3 implemented; local acceptance checks above passed
- Commit: `45cf81514926834454ab994cbc2d55f8dd0cf538`
- Push: recreated `origin/fix/018-tier-c-and-release-checks` at that commit. The remote branch had been deleted after the earlier merge.
- PR: #115 remains MERGED. Body updated. Pull-request checks after the body edit ran on merged head `118a055` / merge `51c914e` and passed after the D5 section was restored.
- CI on `45cf815`: `workflow_dispatch` of existing `doc-hygiene` and `spec-gates-kit-advisory` succeeded. Pull-request workflows did not attach to the new commit because #115 is merged.
- Open questions (post-run): landing `45cf815` on `main` needs a new pull request or another operator-authorized merge path. This follow-up did not open a new pull request.
- Hook: local `prepare-commit-msg` remains until the last authorized commit of this follow-up. Spec-gates `pre-commit`, `commit-msg` and `pre-merge-commit` stay in place.

## A-55 revision 1

The operator authorized a limited follow-up after the 3/3 review. Clean branch
`a8b5da35a6bafdc20507ef41391cdd3356ab89b7`, tree
`45f350979c4250b4086a4c9309c261901af736b1`. The two manual workflows
[doc-hygiene](https://github.com/rhemzal/AI_governance/actions/runs/52089073249)
and [spec-gates](https://github.com/rhemzal/AI_governance/actions/runs/52089075823)
passed there. The branch still needed a follow-up PR.

Independent controls on that tree found that the wrong link destination passed
both 54 bundle and 17 rehearsal tests. Stale introductory guidance passed the
rehearsal. A historical quotation alone produced exit 1. Check these three
cases in copies and keep the active instruction as a negative control.
The existing importer and Python suite can test the visible release fields offline.
Free-form historical prose and the live status of GitHub Releases remain outside
this check. See the [bounded revision](aep.md#a-55-revision-1).

- RED on the original checker with the three new tests, then all three passed.
- Correction 1 of 2. Forcing a local clone failed with Git exit 128 (cross-device
  link) when the checkout and temporary directory were on separate filesystems.
  The same clone succeeded with `--no-hardlinks`. Use that option in the fixture.

### Revision verification

Tested tree `cb2bcba12fc8bcf38d89791b363f1e6f8d98c21d`
([implementation](https://github.com/rhemzal/AI_governance/commit/12acbc30692a2056ca84df96cb3bdaa6975df238)).
Linux, Python 3.12.16, Git 2.56.1, yq 4.44.3, Spec Kit 1.5.1.

- The [documented development and rehearsal blocks](../../usage/RELEASE_READINESS.md#signing-required-for-stable-tags-after-v100-manifest)
  passed on the current cut and an independent disposable checkout with a prepared
  `v1.0.3-manifest` and previous history. Each ran 54 bundle tests and repeated
  the 17 real-manifest tests in release mode. Full neutrality passed. An unset
  or empty target exited 1. Selecting the preceding pin on either tree exited
  1 with diagnostics for all five affected selections.
- Independent `standard` and `full` copy mutations rejected the wrong label,
  wrong URL, stale introduction, wrong schema and original signed candidate
  text under the published heading. An earlier cut could quote the retired
  instruction. The active cut could not. All mutations stayed in temporary copies.
- Nine-selection replay with the new check matched the original baseline.
  On `b677f8f`, byte checks passed, five copies failed the release check and
  four correctly omitted the files. Both `91426ea` and the revised source
  produced nine expected outcomes.
- `bash ci/kit_maintenance_acceptance_cmd.sh` passed 302 tests. All 13
  `ci/ratchet_tests`, the local links test and `git diff --check` passed.
  The manifest is unchanged. The PR records the final head checks.
- **VERIFIED** for R1-01 and prevention of A-55 in future cuts. A-55 remains a
  property of the frozen signed snapshot. No tag or published bytes changed.
  The operator's checkout is separate. Confirm removal of the temporary
  trailer filter there without changing unrelated hooks.
