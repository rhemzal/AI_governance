# Audit Report — AI_governance kit

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance)._

## Signed stable manifest 1.0.3 release closure — 2026-12-27

**Scope:** Wave 8 release closure against the exact signed tag `v1.0.3-manifest`, following `usage/RELEASE_READINESS.md`. Waves 0–7 remain covered by the 27 December 2026 pre-sign review of the integrated tree at commit `5659a9b33cb1498acdef5f08fe1f997083e767bc`. This pass did not repeat the full theory-corpus review. Historical HOLD rows below stay unchanged.

**Audit basis:** Signed annotated OpenPGP tag `v1.0.3-manifest` (tag object `3ca34793029e650bcbada6d5eae7a2a2b811725e`) resolves to commit `5659a9b33cb1498acdef5f08fe1f997083e767bc`, tree `e9711d165f3cc6b05b1ced7f78e3aa1041d978aa`. The tag tree matches the tested `main` tree at that commit. PR #117 head, tested merge and the signed commit shared that tree. `git tag -v v1.0.3-manifest` reported a good maintainer signature. GitHub tag verification reported `verified: true`. The published [GitHub Release](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.3-manifest) is non-draft, non-prerelease, and marked latest. Release ID `499687741`. `published_at` is `2026-12-27T15:17:56Z`. Historical `v1.0.0-manifest` remains unsigned. Previous signed pin `v1.0.2-manifest` remains at tag object `70b993568f4e5c3785afc878e1d7e62cfad95420` and commit `b677f8f77f38f4acc3fa61d4ab3c188e58f3d155`.

**Outcome:** The signed follow-up stable cut was published without changing the manifest schema version or bundle names. Wave 8 technical checks passed. No open High finding was identified. The signed snapshot keeps its prepared-status changelog, version mapping and readiness text; this `main` follow-up records the published pin and does not rewrite the tag. R1-01 is repaired in the signed 1.0.3 installer. The previous signed tag retains its historical A-55 and R1-01 limitations. A downstream adoption cycle on this signed tag is not claimed.

**Exact-tag verification:**

- Fresh detached checkout of the signed tag resolved to commit `5659a9b33cb1498acdef5f08fe1f997083e767bc` and tree `e9711d165f3cc6b05b1ced7f78e3aa1041d978aa`.
- `git diff --exit-code v1.0.2-manifest HEAD -- kit-manifest.yml` — identical; parsed manifest `version` is `1.0`.
- Targeted suite: `test_local_links`, `test_tier_c_profile`, `test_install_opt_in_stack`, and `test_copied_markdown_local_links_resolve` — 36 tests passed, no skips.
- Both [readiness blocks](RELEASE_READINESS.md#signing-required-for-stable-tags-after-v100-manifest) passed for `v1.0.3-manifest`: 54 bundle tests and full neutrality, then 17 real-manifest tests. The previous tag failed in the five `standard`/`full` selections.
- Offline Stop probe — six scripted decisions, zero native sessions, expected baseline reproduced.
- Environment: Linux, Git 2.47.3, Python 3.13.5, mikefarah yq 4.44.3.

| Wave 8 criterion        | Evidence                                                                                                                                                                                   | Result                                                   |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------- |
| Audit clean             | Pre-sign review recorded no open High finding. Exact-tag Wave 8 checks below passed.                                                                                                       | Met for this release closure; scope distinction retained |
| Changelog section cut   | The signed tag contains a versioned `v1.0.3-manifest` section. This follow-up dates that section with the UTC publication date. The immutable tag keeps its prepared-status documentation. | Met in the follow-up change; not part of the tag         |
| Version mapping updated | The signed tag maps `v1.0.3-manifest` as prepared schema `1.0`. This follow-up maps the same tag as the signed published pin.                                                              | Met in the follow-up change; not part of the tag         |

**Playbook Steps 1–5 (light):**

| Step             | Path and evidence                                                                                                                                                                                                                                                      | Result                                  | Limit                                           |
| ---------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- | ----------------------------------------------- |
| 1 Findability    | High-risk boundary work: `constitution/AI_RULES.md`, `ci/ARCHITECTURE_GATES.md`. ADR fields: `adr/ADR_TEMPLATE.md`. Hybrid rules: `architecture/ARCHITECTURE_DECISION_FRAMEWORK.md` §6a. Versioning: `VERSIONING.md`. Timeouts: `constitution/AI_ENFORCEMENT.md` §2.1. | Found                                   | Link and content review; no timed visitor study |
| 2 Consistency    | Tagged `CHANGELOG.md`, `VERSIONING.md` and `usage/RELEASE_READINESS.md` identify the prepared cut and direct readers to confirm publication. Follow-up mapping uses schema `1.0`, unchanged bundle names, defaults `standard`, G2, CM0, Tier A.                        | Met with authorized tag/follow-up split | Tag is not rewritten                            |
| 3 Enforceability | Kit CI, local Wave 8 suites, and the independent Tier C completeness check remain separate. The signed 1.0.3 installer returns a blocking checker status.                                                                                                              | Met                                     | Native IDE dispatch not observed                |
| 4 Architecture   | Framework still requires measurable scenarios, risks, trade-offs and optional-integration boundaries. Offline Stop does not prove live IDE dispatch or autonomous model continuation.                                                                                  | Met                                     | No live IDE session                             |
| 5 Drift controls | `test_v101_skill_identity_must_be_complete_per_editor`; `test_tampered_superpowers_pin_fails_default_check`; `test_incomplete_tier_c_runtime_fails_default_and_strict_checks`; `test_copied_markdown_local_links_resolve`.                                             | Passed                                  | Negative tests are not a live adopter install   |

**Limitations:** Waves 0–7 were not repeated at this tag. External hub URL health and native adopter IDE skill/hook activation were not retested. Offline Stop checks do not establish live IDE dispatch or autonomous model continuation. The immutable tag preserves its pre-publication prepared-status documentation; the follow-up change records the published state without retagging.

## Manifest 1.0.3 release audit

**Scope.** Verify the patch from the signed `v1.0.2-manifest` snapshot to
`v1.0.3-manifest` under the [release playbook](AUDIT_PLAYBOOK.md).
[AEP-019](../specs/019-stable-manifest-1-0-3/aep.md) separates preparation
from the exact-tag audit and publication. The signed 1.0.2 snapshot stays intact.

### Pre-sign review · 27 December 2026

**Decision.** No open High finding in this release review. R1-01 and A-55
are addressed in the proposed distribution. Wave 8, signing and publication
were pending at this pre-sign review. The later exact-tag closure is
recorded above. The previous tag retains both limitations.

**Basis.** Compared `b677f8f77f38f4acc3fa61d4ab3c188e58f3d155` with
`8bd64992382bdb45913f0e046829aaceea7f9e8d`, tree
`9805093e9989df2c370c1630458020133254cc47`. This report is a subsequent
ledger-only edit. Compare the PR and merge trees before signing. Test host
used Linux, Git 2.56.1, Python 3.12.16 and mikefarah yq 4.44.3.

| Wave | Review and result                                                                                                                                                                                                                                                                                                                                                                            |
| ---- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0    | Found all five routes from the README and indexes. Boundary work leads to `constitution/AI_RULES.md` and `ci/ARCHITECTURE_GATES.md`. ADR fields are in `adr/ADR_TEMPLATE.md`, hybrid boundaries in `architecture/ARCHITECTURE_DECISION_FRAMEWORK.md` §6a, schema and pin policy in `VERSIONING.md`, and time limits in `constitution/AI_RULES.md` §6.2. The pin ambiguity is recorded below. |
| 1    | `constitution/ADAPTIVE_GOVERNANCE.md`, `architecture/TERMINOLOGY_GLOSSARY.md` and the adopter contract retain separate G and CM scales. The legacy level labels in gate guidance warn against using them.                                                                                                                                                                                    |
| 2    | `ci/*_GATES.md` and `usage/ADOPTION_ENFORCEMENT_CONTRACT.md` still refer to the gate and maturity mapping in `usage/ENFORCEMENT_MATRIX.md`. No new adopter gate or maturity requirement.                                                                                                                                                                                                     |
| 3    | All nine fresh imports and staged upgrades passed. Both licenses were present. The audit, fix plan and AEP remained outside the copies. Tracked and copied Markdown links resolved. See the counts below.                                                                                                                                                                                    |
| 4    | `AGENTS.md`, `.github/copilot-instructions.md` and the daily enforcement rules match the previous release. Bundle scope, authority and completion checks are unchanged.                                                                                                                                                                                                                      |
| 5    | The only workflow change since 1.0.2 extends the kit gate suite timeout in `.github/workflows/doc-hygiene.yml` to 120 seconds. Ordinary CI runs development checks. Maintainers still supply the intended tag separately. Adopter acceptance and native hook delivery require separate evidence.                                                                                             |
| 6    | Reviewed the unchanged architecture index, decision framework §6a, style matrix, solution taxonomy and RAG index against the activation boundary. Keeping the reviewed snapshot after a failed check trades automatic rollback for recoverability. The trial below measures that outcome. No new theory gap identified. No full reread of the unchanged corpus.                              |
| 7    | Reproduced the four controls below. The installer reported the incomplete activation and the saved check detected an actual failing test. No open High found.                                                                                                                                                                                                                                |
| 8    | Pending at this pre-sign review. Exact-tag Wave 8 and publication are recorded in the closure section above.                                                                                                                                                                                                                                                                                 |

**Distribution.** `kit-manifest.yml` is byte-identical. Counts are base,
plus architecture, plus research, then both. Minimal has 16 / 51 / 178 / 213
files and standard has 143 / 178 / 305 / 340. Full has 345. No paths were added
or removed. Eight files changed in each standard selection and full. Minimal
copies were unchanged. Each clean `--readopt` staged the same bytes and
executable bits as a fresh import. Host-owned files and the active copy
were unchanged during staging.

**Reproduction and controls.** Run the two [readiness blocks](RELEASE_READINESS.md#signing-required-for-stable-tags-after-v100-manifest)
and use disposable adopters for the [two-step procedure](FULL_OPT_IN_ADOPTION_PLAYBOOK.md).

1. **A-55.** At `20ae3f4`, `VERSIONING.md` said “Use the first **published** row”
   and the readiness introduction repeated the instruction. In a prepared
   signed copy that would select the previous release. Both now direct readers
   to verify the matching tag. The old copies failed the current field checks
   in all five selections carrying these documents. The new copies passed for
   `v1.0.3-manifest` and failed in all five for `v1.0.2-manifest`. A separate
   disposable edit using a synthetic publication date and matching links also
   passed both blocks. It establishes format compatibility only.
2. **R1-01.** Installed `standard` plus `research` from the old tag. Preserved
   a local marker and changed the Cursor skill path to `v7.0.0` while the
   installed Superpowers pin was `v7.1.0`. Staging exited 0 and verified 305
   files. After one reviewed switch, both installer and checker exited 1.
   No completion message appeared. The active files matched the reviewed
   snapshot, `.prev` matched the old copy, and both the report and local edit
   survived. Correcting the skill entry restored checker and saved acceptance
   exits to 0 without another switch.
3. **Acceptance.** On a separate clean installation, a saved unittest compared
   a file to `6 * 7`. Changing 42 to 41 and restoring 42 produced exits
   0 → 1 → 0 both directly and via `ci/run_task_acceptance_check.sh`.
   Each record left task outcome at `NOT ASSESSED`.
4. **Conflict.** In a standard plus architecture copy, a local change to
   `VERSIONING.md` and deletion of `usage/AI_ENGINEERING_METHODS.md` survived
   staging. The report flagged the competing change and preserved deletion.
   The active copy stayed untouched.

**Coverage and limits.** The kit maintenance suite passed 302 tests, bundle
suite 54, AEP validator 18 and ratchet 13. The 17 release checks are a subset
of the 54. Full neutrality passed. The clean install and upgrade used Spec Kit
1.5.1 and verified spec-gates 0.7.1. The clean checker returned 0 by default
and 1 in strict mode for unobserved native VS Code Copilot dispatch. Six
scripted Stop decisions matched their baseline. No live IDE, autonomous
continuation, production adoption or signed-tag run is claimed.

## Signed stable manifest 1.0.2 release closure — 2026-12-26

**Scope:** Wave 8 release closure against the exact signed tag `v1.0.2-manifest`, following `usage/RELEASE_READINESS.md`. Waves 0–7 remain covered by the 26 December 2026 independent audit of the integrated tree at commit `b677f8f77f38f4acc3fa61d4ab3c188e58f3d155`. This pass did not repeat the full theory-corpus review. Historical HOLD rows below stay unchanged.

**Audit basis:** Signed annotated OpenPGP tag `v1.0.2-manifest` (tag object `70b993568f4e5c3785afc878e1d7e62cfad95420`) resolves to commit `b677f8f77f38f4acc3fa61d4ab3c188e58f3d155`, tree `4c36949c3f30c76573e40b6397ac0a3a2b6f82b6`. The tag tree matches the tested `main` tree at that commit. `git tag -v v1.0.2-manifest` reported a good maintainer signature. GitHub tag verification reported `verified: true`. The published [GitHub Release](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.2-manifest) is non-draft, non-prerelease, and marked latest. `published_at` is `2026-12-26T22:42:10Z`. Historical `v1.0.0-manifest` remains unsigned. Previous signed pin `v1.0.1-manifest` remains at `bca99da0ee8b33d6b3c75b353beead84637d78eb`.

**Outcome:** The signed follow-up stable cut was published without changing the manifest schema version or bundle names. Wave 8 technical checks passed. An independent post-release audit confirmed the public release, signed tag, source commit and tree, unchanged manifest contract, and the same Wave 8 technical results. No open High finding was identified. A-55 is a new Medium contradiction: the signed `standard` and `full` copies still contain candidate-status documentation. This `main` follow-up repairs the current pin wording and does not rewrite the tag. R1-01 remains a separate open Medium repair: the Tier C installer can exit 0 with an incomplete installation. R1-02 is closed in this follow-up by replacing the workstation path with a portable evidence identifier. A downstream adoption cycle on this signed tag is not claimed.

**Independent post-release verification:** Anonymous GitHub API queries returned release ID `498936543`, published `2026-12-26T22:42:10Z`, draft false, prerelease false, and Latest. The release notes disclose the Tier C installer limitation. Tag object `70b993568f4e5c3785afc878e1d7e62cfad95420` points at commit `b677f8f77f38f4acc3fa61d4ab3c188e58f3d155`. GitHub reported `verified: true`. Local tag verification passed with the maintainer key; the primary key matched the verified `v1.0.1-manifest` tag. The remote ref and peeled target matched before and after the independent checks. Manifest `1.0` and the `kit-manifest.yml` blob match `v1.0.1-manifest`. Defaults remain standard, G2, CM0 and Tier A. PR #113 head, tested merge and final `main` shared tree `4c36949c3f30c76573e40b6397ac0a3a2b6f82b6`. Five applicable jobs passed; the waiver job was skipped. No separate push run was found for the release commit. The independent Wave 8 reproduction used Linux, Git 2.56.1, Python 3.12.16 and mikefarah yq 4.44.3: 12 focused tests and 39 bundle tests passed with zero skips, full neutrality passed, and six offline Stop decisions reproduced the expected baseline. Three additional P0.1–P0.3 regressions passed and are separate from those 51 tests. Earlier real-host trials were not repeated. This independent pass does not certify the timing of the operator’s original Wave 8 run.

**Independent findability and consistency notes:** High-risk planning is in `usage/AEP_VALIDATION.md` and `usage/PROACTIVE_TRIGGER_MAP.md`. Timeouts are also stated in `constitution/AI_RULES.md`. Fresh import and independent `--check` passed for all nine selections. Both licenses were present. Maintainer ledgers stayed out of the copies. File integrity and neutrality do not validate release status.

| Wave 8 criterion        | Evidence                                                                                                                                                                                                                                | Result                                                   |
| ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------- |
| Audit clean             | Independent 26 December 2026 audit of the integrated tree recorded no open High finding. Exact-tag Wave 8 checks below passed.                                                                                                          | Met for this release closure; scope distinction retained |
| Changelog section cut   | At independent review, remote `main` still listed this release under Unreleased. This follow-up dates `v1.0.2-manifest` with the UTC publication date. The immutable tag keeps its candidate-status documentation and is not rewritten. | Met in the follow-up change; not part of the tag         |
| Version mapping updated | At independent review, remote `VERSIONING.md` and `usage/RELEASE_READINESS.md` still directed readers to `v1.0.1-manifest`. This follow-up maps `v1.0.2-manifest` to manifest `1.0` as the signed published pin.                        | Met in the follow-up change; not part of the tag         |

**Exact-tag verification:**

- Clean detached checkout of the signed tag resolved to commit `b677f8f77f38f4acc3fa61d4ab3c188e58f3d155` and tree `4c36949c3f30c76573e40b6397ac0a3a2b6f82b6`.
- `git diff --exit-code bca99da0ee8b33d6b3c75b353beead84637d78eb HEAD -- kit-manifest.yml` — identical; parsed manifest `version` is `1.0`.
- Targeted suite: `test_local_links`, `test_tier_c_profile`, and `test_copied_markdown_local_links_resolve` — 12 tests passed, no skips.
- `KIT_MANIFEST_JSON=… timeout 60s python3 -B -m unittest discover -s ci/bundle_tests -v` — 39 tests passed; the two `FAIL: disk full` lines are expected negative-path fixture output.
- `python3 -B -m ci.check_bundle_neutrality --bundles full` — PASS.
- Offline Stop probe — six scripted decisions, zero native sessions, expected baseline reproduced.
- Playbook Steps 1–5 on the tagged tree: findability routes present; tagged docs still describe the candidate pin, which is the authorized tag state; CI, local tests and the independent Tier C completeness check remain distinct; architecture framework still requires measurable scenarios and hybrid boundaries; negative tests cover incomplete Superpowers identity, tampered pin checksum, missing Tier C runtime, and copied-tree local links. `test_tracked_markdown_links_resolve` checks existing repository links and is not the copied-tree negative control.

**Playbook Steps 1–5 (light):**

| Step             | Path and evidence                                                                                                                                                                                                                                                                                                | Result                                  | Limit                                           |
| ---------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- | ----------------------------------------------- |
| 1 Findability    | High-risk boundary work: `constitution/AI_RULES.md`, `ci/ARCHITECTURE_GATES.md`. ADR fields: `adr/ADR_TEMPLATE.md`. Hybrid rules: `architecture/ARCHITECTURE_DECISION_FRAMEWORK.md` §6a. Versioning: `VERSIONING.md` and `architecture/DATA_MODELING_GUIDE.md`. Timeouts: `constitution/AI_ENFORCEMENT.md` §2.1. | Found                                   | Link and content review; no timed visitor study |
| 2 Consistency    | Tagged `CHANGELOG.md`, `VERSIONING.md` and `usage/RELEASE_READINESS.md` still describe the candidate. Follow-up mapping uses schema `1.0`, unchanged bundle names, defaults `standard`, G2, CM0, Tier A.                                                                                                         | Met with authorized tag/follow-up split | Tag is not rewritten                            |
| 3 Enforceability | Kit CI, local Wave 8 suites, and manual Tier C completeness remain separate. Installer exit 0 is not sufficient; see R1-01.                                                                                                                                                                                      | Met with recorded Medium follow-up      | Native IDE dispatch not observed                |
| 4 Architecture   | Framework still requires measurable scenarios, risks, trade-offs and optional-integration boundaries. Offline Stop does not prove live IDE dispatch or autonomous model continuation.                                                                                                                            | Met                                     | No live IDE session                             |
| 5 Drift controls | `test_v101_skill_identity_must_be_complete_per_editor`; `test_tampered_superpowers_pin_fails_default_check`; `test_incomplete_tier_c_runtime_fails_default_and_strict_checks`; `test_copied_markdown_local_links_resolve`.                                                                                       | Passed                                  | Negative tests are not a live adopter install   |

**Limitations:** Waves 0–7 were not repeated at this tag. External hub URL health and native adopter IDE skill/hook activation were not retested. The earlier real-host Tier C trials were not repeated in the independent post-release pass. Offline Stop checks do not establish live IDE dispatch or autonomous model continuation. The immutable tag preserves its pre-publication candidate-status documentation; the follow-up change records the published state without retagging.

### A-55 — Signed copies still describe the candidate pin

- **ID**: A-55
- **Severity**: Medium
- **Category**: contradiction
- **Evidence**: On the signed commit, `VERSIONING.md` still said “Keep using `v1.0.1-manifest` until then.” `CHANGELOG.md` still listed the cut under Unreleased. `usage/RELEASE_READINESS.md` still described `v1.0.2-manifest` as an unpublished candidate. `usage/FIX_PLAN.md` still said signing remains on hold. The public signed release already existed. The same kind of inconsistency appeared in historical A-54.
- **Impact**: All four `standard` selections and `full` copied the three candidate-status documents `CHANGELOG.md`, `VERSIONING.md` and `usage/RELEASE_READINESS.md`. The four `minimal` selections omitted them. File integrity and neutrality do not validate release status. A later `main` change cannot change the contents of the signed snapshot.
- **Fix proposal**: Complete the publication record on `main`, including `usage/FIX_PLAN.md` and the N-01 pin row. Keep the signed tag unchanged. Direct readers of the signed copy to current `main` or a later signed tag for published-status wording. For future cuts, check the selected version documents in a staged `standard` copy before signing, and keep facts known only after publication in the follow-up.
- **Verification**: Review this documentation diff and PR CI. After merge, read back the current pin, dated changelog, audit entry, readiness and fix plan from `main`. Compare with GitHub Latest and confirm the signed object still matches.
- **Status**: Open for the signed `v1.0.2-manifest` snapshot. The `main` follow-up repairs current pin documentation and does not rewrite the tag. AEP-018 adds a pre-sign check on copied documents for future cuts.
- **Prevention evidence (AEP-018)**: Import `--check` still passed on the signed tag. The copied-document check failed in the five `standard`/`full` selections and omitted the four `minimal` selections. The same check passed on all nine selections from `91426ea`. A deliberately wrong `KIT_RELEASE_TAG` failed with a named diagnostic. The previous published tag `v1.0.1-manifest` also failed on current copies. A correct readiness heading with a wrong published pin or candidate body failed, and schema `1.0.1` failed. A synthetic `v1.0.3-manifest` checkout kept `v1.0.2-manifest` history and passed the bundle suite.
- **Independent review**. On `a8b5da3`, an older release URL under the correct
  label and a conflicting introductory pin both escaped detection. A quotation
  in an earlier cut incorrectly blocked the current version. The
  [follow-up](../specs/018-tier-c-and-release-checks/progress.md#a-55-revision-1)
  checks the active fields in copied files and keeps these cases as regressions.

### R1-01 — Installer exit can mislead automation

- **ID**: R1-01
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `governance/experimental/spec_gates/install-opt-in-stack.sh` runs the completeness checker and ignores a blocking failure. An upgrade can report an incomplete install and still exit 0.
- **Impact**: A caller that trusts installer exit alone can enable a partially migrated project. The independent completeness check and saved acceptance command remain required after installation.
- **Fix proposal**: In a separate follow-up, propagate the blocking result and distinguish an activated snapshot that still needs manual migration from a finished installation. This documentation closeout does not implement that repair.
- **Verification**: Add an end-to-end stale-entry switch case. Until then, run `check-opt-in-stack.sh` and `ci/run_task_acceptance_check.sh` after the installer.
- **Status**: Open on the signed `v1.0.2-manifest` snapshot. The installer on `main` and in signed `v1.0.3-manifest` propagates the checker status after PR #115. The signed 1.0.2 installer is unchanged.
- **Repair evidence (AEP-018)**: `test_switch_with_stale_skill_propagates_checker_failure` reproduced installer exit 0 with one blocking gap, then required the installer to return the checker status, keep `.prev` and the stale skill, omit the success banner, and recover by retargeting the skill without a second switch. `test_stack_refresh_propagates_blocking_gaps_and_keeps_advisory_success` covers `--stack-only`, full install, a preserved invalid skill and advisory-only success. A failing boundary gate or saved acceptance command still stops the installer.

### R1-02 — Maintainer log reference

- **ID**: R1-02
- **Severity**: Low
- **Category**: security
- **Evidence**: The AEP-017 progress ledger previously named a workstation evidence path. The path is omitted here. All nine manifest copies exclude that ledger.
- **Impact**: The full public source contained a local path.
- **Fix proposal**: Replace the workstation location with a portable evidence identifier and the tested revision.
- **Verification**: The follow-up ledger uses a portable revision identifier. Selected-copy neutrality remains required.
- **Status**: Closed in this follow-up.

## v1.0.2-manifest candidate audit 2026-12-26

**HOLD.** Candidate checks below ran on the unpublished branch
`release/017-v1.0.2-manifest-candidate`. The signed pin remains
[`v1.0.1-manifest`](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.1-manifest)
at `bca99da0ee8b33d6b3c75b353beead84637d78eb`. [PR #110](https://github.com/rhemzal/AI_governance/pull/110)
is still open. This pass does not recommend signing. A matching `main` tree
after merge is still required. Historical rows below stay unchanged.

### Candidate baseline

- Tested revision for suites, copies, neutrality and the isolated Tier C
  trials: commit `f9843e124cfe061c3c5a7335c13323ac60ccef22`, tree
  `38ec87512bb2c5655326c35477558fe8e98cb8f7`. Repair basis:
  `b032df9dacc03e569696e65cc82667c75cd231f5`.
- `kit-manifest.yml` is byte-identical to the signed pin. Manifest version
  stays `1.0`. Defaults stay `standard`, G2, CM0 and Tier A.
- Linux, Python 3.13.5, Git 2.47.3, mikefarah yq 4.44.3, disposable
  `cosign` v3.1.7. Spec Kit CLI 1.5.1 was available under
  `.tools/specify-venv/` for the kit suites. The isolated trials used their
  own homes and downloaded CPython 3.12.16 through `uv`.
- Proposed tag `v1.0.2-manifest` is absent locally and on the remote. No
  GitHub Release exists for that tag.

| Existing checks    |  Passed |
| ------------------ | ------: |
| `ci/tests`         |      18 |
| `ci/gate_tests`    |     296 |
| `ci/bundle_tests`  |      39 |
| `ci/ratchet_tests` |      13 |
| **Total**          | **366** |

No skip was reported. The historical 357-test count is the 25 December
baseline. Full-selection neutrality passed. The offline Stop probe reproduced
six scripted decisions with zero native sessions. Kit bundled cross-references
for `minimal`, `standard` and `full` passed with yq on `PATH`.

### Distribution, neutrality and GitHub metadata

Nine fresh copies from the candidate and nine staged upgrades from the signed
pin passed, matching the counts in the 25 December table. Usage-guide links
passed in all nine copies. File modes, selected bytes, both licenses and
exclusion of maintainer ledgers matched the candidate source. The
`standard + architecture` conflict control kept a local edit and a deliberate
deletion. GitHub metadata showed all 26 reviewed targets as public, including
the same two archived repositories as the previous audit.

### Isolated Tier C trials

Each trial used a disposable Git project, a committed sample function and
`python3 -m unittest -v test_release_fixture`. No mock or download skip was
used for the projecting installs.

| Trial                | Observation                                                                                                                                                                                                                                                               |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Clean install        | The reviewed installer imported `standard + research`, copied Superpowers 7.1.0, verified the spec-gates 0.7.1 archive hash and Sigstore identity, and installed Specify CLI 1.5.1. Default completeness reported `install usable` with one advisory native-dispatch gap. |
| Acceptance           | Native unittest and the installed wrapper both passed, then failed after the fixture returned a wrong sum, then passed after restore. Evidence recorded `PASS`/`FAIL` with `Task outcome: NOT ASSESSED`.                                                                  |
| Two-call upgrade     | A bootstrap from the signed pin staged `.next` and the report; the active snapshot stayed on the old bytes. `--switch-snapshot` activated the candidate, kept `.prev` and the report, and completed a real projecting install.                                            |
| Upgrade completeness | After that upgrade the preserved Cursor `governed-work` entry still named `v7.0.2`. The checker reported the stale pin and exited 1. The VS Code entry named `v7.1.0`. HOW_TO_IMPORT already requires retargeting a leftover `v7.0.2` skill.                              |
| Recovery             | The documented rollback restored the signed-pin snapshot bytes.                                                                                                                                                                                                           |

`--strict` on the clean install exited 1 because of the advisory native-dispatch
gap, which is the existing strict behavior. Native Cursor Stop and VS Code
Copilot `agentStop` dispatch were not observed. Live recovery after a Stop
block remains unproven.

### Release playbook coverage

Scope: release. Steps 1–5 and Waves 0–7 were rechecked against this candidate
tree, using the previous release audits as the corpus baseline and this run
for distribution, installer and acceptance evidence.

| Step             | Result                                                                                                                                                                                                                                                                                                  |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 Findability    | High-risk boundary work is in `constitution/AI_RULES.md`, `usage/QUICKGUIDE.md` and `ci/ARCHITECTURE_GATES.md`. ADR fields are in `adr/ADR_TEMPLATE.md`. Hybrid rules are in `architecture/ARCHITECTURE_DECISION_FRAMEWORK.md` §6a. Versioning is in `VERSIONING.md`. Timeouts are in `DEVELOPMENT.md`. |
| 2 Consistency    | Candidate docs keep the published pin at `v1.0.1-manifest` and mark `v1.0.2-manifest` unpublished.                                                                                                                                                                                                      |
| 3 Enforceability | Bundle `--check`, neutrality, no-op acceptance refusal, prerequisite refusal and incomplete Tier C reporting ran on this candidate or its repair basis.                                                                                                                                                 |
| 4 Theory         | No new architecture-style change in this cut. Hybrid ADR fields remain in the framework.                                                                                                                                                                                                                |
| 5 Drift          | Three controls below.                                                                                                                                                                                                                                                                                   |

| Drift control                                                     | Status                                           |
| ----------------------------------------------------------------- | ------------------------------------------------ |
| Saved or documented-wrapper no-op acceptance                      | Detected; repair evidence on the AEP-016 branch. |
| Fresh projecting install without `cosign`                         | Detected before host writes.                     |
| Preserved editor skill still naming `v7.0.2` after a real upgrade | Detected by the default checker, exit 1.         |

No new open High finding was recorded in this candidate pass. The four
AEP-016 rows remain verified on the repair branch. Final signing stays on
HOLD until the candidate and its predecessors are on `main` and the required
GitHub jobs match that tree.

## Tier C pre-release audit 2026-12-25

**HOLD the proposed `v1.0.2-manifest` cut** at audit time. Four findings
concerned the optional installer and its verification. A fresh copy and a
staged upgrade through the bundle importer succeeded. Neither operation
exercises the full installer. [AEP-016](../specs/016-installation-integrity/aep.md)
owns repairs. [AEP-017](../specs/017-stable-manifest-1-0-2/aep.md) owns the
subsequent release decision. Repair evidence is appended below; the
historical rows stay unchanged.

### Baseline and coverage

- The [published signed pin](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.1-manifest)
  resolves to `bca99da0ee8b33d6b3c75b353beead84637d78eb`. GitHub reported a valid tag
  signature. The [comparison](https://github.com/rhemzal/AI_governance/compare/v1.0.1-manifest...933ea57f4b75474effe7d4371c6a2fa69d02a712)
  through [PR #109](https://github.com/rhemzal/AI_governance/pull/109) covers 27 commits
  and 226 files. The manifest is byte-identical at version `1.0`.
- Audited main commit `933ea57f4b75474effe7d4371c6a2fa69d02a712`.
  A local reconstruction had the same Git tree `54f2a041d91deb9a3c16bd376fc5266b9197c948`.
  Local tests used that tree and a checkout of the actual previous commit.
  [PR hygiene](https://github.com/rhemzal/AI_governance/actions/runs/51810992267)
  also passed on the same content. No new release or downstream installation took place.
- Linux, Python 3.12.16, Git 2.56.1, yq 4.44.3, Lychee 0.24.2.
  The initial gate run skipped the running-workflow case. With Spec Kit CLI
  1.5.1 available, the complete rerun passed without skips. The final counts
  below exclude the initial run.

| Existing checks    |  Passed |
| ------------------ | ------: |
| `ci/tests`         |      18 |
| `ci/gate_tests`    |     287 |
| `ci/bundle_tests`  |      39 |
| `ci/ratchet_tests` |      13 |
| **Total**          | **357** |

The full selection passed the neutrality scan. GitHub metadata showed all
26 reviewed targets as public at the time, including two archived repositories.
This visibility check does not verify each remote page.

### Copy and re-adoption controls

In disposable Git projects, copy from the old pin, verify the copy, then use
`ci/import_bundle.py --readopt --previous` with that full SHA. Compare the staged
directory in a separate `--check` invocation against the new source. All nine
unmodified cases passed. Root files and the active copy stayed unchanged.
No selected file disappeared. Counts describe this tree only.

| Selection                          | Previous | Audited | Added | Modified |
| ---------------------------------- | -------: | ------: | ----: | -------: |
| minimal                            |       16 |      16 |     0 |        3 |
| minimal + architecture             |       51 |      51 |     0 |        5 |
| minimal + research                 |      176 |     178 |     2 |        6 |
| minimal + architecture + research  |      211 |     213 |     2 |        8 |
| standard                           |      139 |     143 |     4 |       33 |
| standard + architecture            |      174 |     178 |     4 |       35 |
| standard + research                |      299 |     305 |     6 |       36 |
| standard + architecture + research |      334 |     340 |     6 |       38 |
| full                               |      339 |     345 |     6 |       38 |

A separate `standard + architecture` copy kept a local edit to
`constitution/AI_RULES.md` and a deliberate deletion of `usage/AI_ENGINEERING_METHODS.md`.
The report identified the conflict and deletion. This case was judged by the
preserved content and report because it should differ from a fresh copy.

### Four open release findings

Each trial used an isolated Git project and temporary home. The full installer
lacked `cosign`. The trials inspected the resulting files even when installation
failed. The saved-command observations came from these partial installations.

| ID   | Input and observation                                                                                                                                                                                                                                                                                                                                                                                                            | Impact                                                                                                                           |
| ---- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| P0.1 | Starting with the old `standard + research` snapshot, the [documented upgrade](../governance/experimental/spec_gates/OPT_IN_STACK.md) staged `.next` and a report (exit 0). The second call with `--switch-snapshot` tried to stage again and exited 1. In a separate trial with no candidate, a direct switch replaced an earlier report, lost the sentinel in `.prev` and activated a new snapshot before failing on `cosign`. | The reviewed upgrade stalls. A direct switch can lose the rollback copy and activate unreviewed content.                         |
| P0.2 | For each of `true`, `:` and `exit 0`, the [runner](../ci/run_task_acceptance_check.sh) rejected direct input with exit 2. Running through the saved wrapper produced exit 0 and `PASS`. A real passing test returned 0 and a missing test module returned 1 through both routes.                                                                                                                                                 | A command that checks nothing can pass. The separate task result correctly remained `NOT ASSESSED`.                              |
| P0.3 | A fresh full install exited 1 with `install: cosign required` after creating 372 files in this fixture, including hook configuration and the acceptance wrapper. The [projection script](../governance/experimental/spec_gates/install-and-project.sh) also requires `unzip`. Only missing `cosign` was exercised here.                                                                                                          | A predictable prerequisite failure leaves a partially configured host. The file count is an observation, never a pass threshold. |
| P0.4 | Without the Spec Kit environment or projected verifier, the [checker](../governance/experimental/spec_gates/check-opt-in-stack.sh) said `install usable` with three gaps (exit 0, strict exit 1 with the same summary). A second fixture had a valid Superpowers 7.1.0 pin and two preserved editor entries pointing to absent 7.0.2. Both entries were marked OK.                                                               | A host can appear ready while its declared Tier C checks or selected editor routes cannot run.                                   |

The [offline Stop probe](../research/experiments/agent-continuity/tier_c_stop_probe.py)
reproduced six scripted decisions with zero native sessions. The earlier
[Copilot study](../specs/014-copilot-continuity/aep.md) observed native allowance
after repair. It did not observe live continuation following a block.
This focused audit leaves release closure and a clean, real Tier C install open.
Record repair evidence separately so these baseline observations remain intact.

### Repair evidence 2026-12-26

The baseline rows above stay unchanged. Repairs ran on branch
`fix/016-installation-integrity` from planning commit
`daf2dc68c85a6e2ee182060b6f895944bccc728e`. Linux, Python 3.13.5, Git 2.47.3.
Host `cosign` was absent. Public-script replays used disposable Git projects
and a temporary home. Focused regressions:
`test_readopt_switch_activates_reviewed_snapshot_once`,
`test_switch_refuses_unsafe_snapshot_transitions_before_writes`,
`test_switch_restores_active_tree_when_activation_fails`,
`test_installer_refuses_noop_acceptance_before_saving`,
`test_saved_legacy_wrapper_refuses_no_op_commands`,
`test_direct_and_saved_routes_run_real_pass_and_fail_commands`,
`test_full_install_refuses_missing_projection_tools_before_writes`,
`test_incomplete_tier_c_runtime_fails_default_and_strict_checks`,
`test_stale_governed_work_pin_is_reported_per_editor`.

| ID   | After repair                                                                                                                                                                                                                                                                                     | Control                                                                       |
| ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------- |
| P0.1 | First call staged `.next` and the report, exit 0, active tree unchanged. `--switch-snapshot` activated the reviewed candidate, kept `.prev` and the report. Documented rollback restored the old bytes. A missing candidate exited 1 and left an occupied `.prev` and leftover report untouched. | Local policy edit, deliberate deletion and host `AGENTS.md` survived staging. |
| P0.2 | Installer `--bootstrap` with `true` exited 1 and wrote nothing. Direct, saved, and documented wrapper `true`, `:`, and `exit 0` exited 2 with no PASS evidence. A real passing unittest exited 0 and a failing assertion exited 1 on the saved route.                                            | Absent override still falls back to a real saved command.                     |
| P0.3 | Fresh full install without `cosign` exited 1 and left only the original host files.                                                                                                                                                                                                              | `--bootstrap` still completed without projection tools.                       |
| P0.4 | Missing Spec Kit venv or projected verifier produced `incomplete Tier C` and exit 1 for default and `--strict`. Stale Cursor and VS Code entries naming `v7.0.2` were reported and left unchanged.                                                                                               | Profile reminders and unverified native dispatch remained advisory.           |

Limitations: this repair pass did not run a live download install. The
successful public-script switch continuation used stubbed projection tools.
A real Tier C install remains an AEP-017 check. The focused suite grew beyond
the historical 357-test baseline; later candidate counts belong to that run.

## Signed stable manifest 1.0.1 release closure — 2026-12-21

**Scope:** Wave 8 release closure against the exact signed tag `v1.0.1-manifest`, following `usage/RELEASE_READINESS.md`. Waves 0–7 remain covered by the preceding post-adopter audit on `v0.3.3` and the `v1.0.0-manifest` Wave 8 closeout; this pass did not repeat the full theory-corpus review.

**Audit basis:** Signed annotated tag `v1.0.1-manifest` (tag object `a29cda2893f359089afc22fcf135cfd8a221f401`) resolves to commit `bca99da0ee8b33d6b3c75b353beead84637d78eb`. The tag tree matches the tested `main` tree at that commit. `git tag -v v1.0.1-manifest` reported a good maintainer signature. GitHub tag verification reported `verified: true`. The published [GitHub Release](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.1-manifest) is non-draft, non-prerelease, and marked latest. Historical `v1.0.0-manifest` remains at commit `ce6abbaca58df9fa5a63291865a2e701acf3e2a7` and unsigned.

**Outcome:** The signed follow-up stable cut was published without changing the manifest schema version or bundle names. Wave 8 checks passed, and no new open High finding was identified. A downstream adoption cycle on this signed tag is not claimed.

| Wave 8 criterion        | Evidence                                                                                                                                                                             | Result                                                   |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------- |
| Audit clean             | Preceding audits recorded no open High finding. Focused drift-detection controls passed on the tagged tree.                                                                          | Met for this release closure; scope distinction retained |
| Changelog section cut   | `CHANGELOG.md` has a dated `v1.0.1-manifest` section. This closeout updates current `main` from prepared wording to the published release state. The immutable tag is not rewritten. | Met                                                      |
| Version mapping updated | Current `VERSIONING.md` maps `v1.0.1-manifest` to manifest `1.0` as the signed published pin and identifies `main` as stable development.                                            | Met                                                      |

**Exact-tag verification:**

- `timeout 60s python3 -m unittest discover -s ci/tests -q` — 18 tests passed.
- `timeout 120s python3 -m unittest discover -s ci/gate_tests -q` — 270 tests passed.
- `KIT_MANIFEST_JSON=… timeout 60s python3 -m unittest discover -s ci/bundle_tests -q` — 39 tests passed; the two `FAIL: disk full` lines are expected negative-path fixture output.
- Parsed `v1.0.0-manifest:kit-manifest.yml` and `v1.0.1-manifest:kit-manifest.yml`: both `version: "1.0"`; bundle names unchanged.
- Selected snapshot sizes: `minimal` 16; `standard` 139; `standard`+`architecture` 174; `full` 339.
- `python3 -m ci.check_bundle_neutrality --bundles full` — PASS.
- Four focused drift controls passed: bundle missing/changed/extra/symlink detection; malformed AEP example rejection; invalid/missing gate-source detection; and deleted numbered-ADR detection.
- GitHub `doc-hygiene` run [50692092251](https://github.com/rhemzal/AI_governance/actions/runs/50692092251) passed on the same tree as the tag.

**Limitations:** Waves 0–7 were not repeated at this tag. External hub URL health and native adopter IDE skill/hook activation were not retested. The immutable tag preserves its pre-publication candidate-status documentation; current `main` records the published state without retagging. A first gate-suite run in a `/tmp` worktree failed two local `git clone --local` fixtures with a cross-device link error; the same suite passed on the matching checkout of the tagged tree.

## Stable-tag adopter follow-up — 2026-12-04

**Scope:** Verify the post-release downstream copy adoption of stable manifest `1.0`; this is follow-up evidence, not a change to the already-published release.

**Audit basis:** The adopter's committed manifest and adoption record identify tag `v1.0.0-manifest`, source commit `ce6abbaca58df9fa5a63291865a2e701acf3e2a7`, manifest `1.0`, and bundles `standard` + `architecture`. On the authorized adopter host, the checkout was clean on `main`; its root manifest and copied kit manifest carried the reported pin and version.

**Verification:** A fresh shallow checkout of `v1.0.0-manifest` was confirmed at the exact source SHA. The read-only importer check against the adopter's `vendor/AI_governance/` copy passed: `PASS: verified 170 files; bundles=standard,architecture`. The temporary source checkout was removed, and the adopter worktree remained clean. Downstream repository and commit identifiers are omitted from this public report.

**Outcome:** Stable-tag adoption follow-up is complete. This verifies selected-file parity for the declared bundles; it does not claim a new downstream runtime test run, activation of optional CI/IDE controls, or a full repeat of Waves 0–7.

## Stable manifest 1.0 release closure — 2026-12-02

**Scope:** Wave 8 release closure against the exact stable tag, following the release sequence in `usage/RELEASE_READINESS.md`. Waves 0–7 and the tagged adopter precondition are covered by the preceding post-adopter release audit on `v0.3.3`; this pass did not repeat the full theory-corpus review.

**Audit basis:** Annotated tag `v1.0.0-manifest` (tag object `4728cbae24bcd883594a35e3eb92d501b972087c`) resolves to commit `ce6abbaca58df9fa5a63291865a2e701acf3e2a7`. The tag's tree matches the tested release-candidate tree. The published [GitHub Release](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.0-manifest) is non-draft and non-prerelease. Historical `v1.0.0` remains at `5c47248409dac3f870395cb79f4cc8841cf9ed7a`.

**Outcome:** The stable manifest `1.0` contract was published without changing manifest structure, bundle names, or selected paths. Wave 8 checks passed, and no new open High finding was identified. The downstream stable-tag adoption follow-up was completed on 2026-12-04; see the later entry above.

| Wave 8 criterion        | Evidence                                                                                                                                                                              | Result                                                   |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------- |
| Audit clean             | The preceding post-adopter audit completed Waves 0–7 on `v0.3.3` with no open High finding. Four targeted drift-detection controls passed on the release tree.                        | Met for this release closure; scope distinction retained |
| Changelog section cut   | `CHANGELOG.md` has a dated `v1.0.0-manifest` section; this closeout updates current `main` from candidate wording to the published release state. The immutable tag is not rewritten. | Met                                                      |
| Version mapping updated | Current `VERSIONING.md` maps `v1.0.0-manifest` to manifest `1.0` and identifies `main` as stable development.                                                                         | Met                                                      |

**Exact-tag verification:**

- `timeout 60s python3 -m unittest discover -s ci/tests -q` — 18 tests passed.
- `timeout 60s python3 -m unittest discover -s ci/gate_tests -q` — 250 tests passed.
- `python3 -c 'import json, yaml; print(json.dumps(yaml.safe_load(open("kit-manifest.yml", encoding="utf-8"))))' > /tmp/ai-governance-manifest.json && KIT_MANIFEST_JSON=/tmp/ai-governance-manifest.json timeout 60s python3 -m unittest discover -s ci/bundle_tests -q` — 36 tests passed; the two `FAIL: disk full` lines are expected negative-path fixture output.
- Parsed `v0.3.3:kit-manifest.yml` and `v1.0.0-manifest:kit-manifest.yml` and confirmed they are identical after excluding `version`; the only manifest change is `0.2` → `1.0`.
- `git diff --check v0.3.3..v1.0.0-manifest` — passed; the tagged tree matches the tested candidate tree.
- Four focused drift controls passed: bundle missing/changed/extra/symlink detection; malformed AEP example rejection; invalid/missing gate-source detection; and deleted numbered-ADR detection.
- GitHub `doc-hygiene` run [46942174933](https://github.com/rhemzal/AI_governance/actions/runs/46942174933) passed on the same tree. GitHub reported no PR-associated status checks for the candidate branch; `main` has no active branch rules requiring them.
- GitHub Release for `v1.0.0-manifest` is published as a non-draft, non-prerelease release and marked latest.

**Three drift/bypass scenarios revalidated:**

| Scenario                                                                                | Detection/control                                                                                                                                             | Result                               |
| --------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------ |
| A bundle snapshot silently loses, changes, adds, or symlinks a selected file.           | `ci/bundle_tests/test_import_bundle.py::test_missing_changed_extra_and_symlink_target_fail_read_only_verification`                                            | Detected; focused test passed.       |
| Example or malformed fenced content is mistaken for an authoritative AEP.               | `ci/tests/test_validate_aep.py::test_fenced_examples_are_not_authoritative_declarations_or_markers`                                                           | Detected; focused test passed.       |
| Missing/invalid gate sources or a deleted numbered ADR falsely satisfy reference gates. | `ci/gate_tests/test_reference_gates.py::test_python_missing_empty_invalid_and_symlinked_sources_fail` and `::test_deleted_numbered_adr_does_not_satisfy_gate` | Detected; both focused tests passed. |

**Limitations:** Waves 0–7 were not repeated at the stable tag; their evidence remains the preceding post-adopter audit against `v0.3.3`. External hub URL health and native adopter IDE skill/hook activation were not retested. The immutable tag preserves its pre-publication candidate-status documentation; current `main` records the published state without retagging.

## Post-adopter release audit — 2026-12-02

**Scope:** `release`; Steps 1–5 and Waves 0–7 of `usage/AUDIT_PLAYBOOK.md`, after a downstream adopter completed the tagged `v0.3.3` adoption. Wave 8 stable-release actions were not authorized or performed.

**Audit basis:** Upstream tag `v0.3.3` and upstream `main` both resolve to `0fd5ff420b5e38112121f022e048555a7655a54f`. A downstream adopter manifest records that `v0.3.3` source SHA and `standard` + `architecture`; a fresh read-only comparison verified 170 selected files against that source. The downstream repository and its commit identifiers are omitted from this public report.

**Outcome:** The tagged adopter cycle and its applicable importer check are complete. One release-status contradiction, A-54, was found and resolved in this audit. No open High finding remains in the reviewed scope. This is not a stable manifest `1.0` release, GitHub Release, or release-tag attestation.

**Affected files:** `README.md`, `VERSIONING.md`, `CHANGELOG.md`, `usage/RELEASE_READINESS.md`, `usage/FIX_PLAN.md`, and `usage/AUDIT_REPORT.md`.

| Wave                             | Areas examined and evidence                                                                                                                     | Result and limitations                                                                                                                                                                                                                        |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0 — Baseline & scavenger         | README, manifest, hub indexes, release/version metadata, and the five scavenger topics.                                                         | All five topics were found at the paths below. No timed usability study was recorded. A-54 identified stale adopter-cycle status in release documentation.                                                                                    |
| 1 — Level taxonomy               | Adaptive governance, CI minimum adoption, enforcement contract, and terminology glossary.                                                       | Governance Level (G0–G4) and CI Maturity (CM0–CM3) remain distinct; no unqualified bare `L0`–`L3` conflict was found in the reviewed normative paths.                                                                                         |
| 2 — Gate × maturity alignment    | `ci/*_GATES.md`, enforcement matrix, adoption contract, workflow declarations, and GitHub branch metadata.                                      | Gate timing and adopter defaults remain aligned. GitHub reports upstream `main` is not protected, consistent with the documented status; CI execution is not represented as required branch protection.                                       |
| 3 — Bundle & import graph        | Manifest, bundle guide, import procedure, agent projections, doc-hygiene workflow, and the merged downstream snapshot.                          | The pinned importer verified 170 `standard` + `architecture` files byte-for-byte. Local `yq` was absent; the bundle suite used a PyYAML manifest conversion. The gate suite's pinned yq canary passed.                                        |
| 4 — Agent projection parity      | `AGENTS.md`, Copilot instructions, and daily enforcement.                                                                                       | Quick rules, authority, and bundle-aware routing remain aligned. No fresh adopter IDE session or native skill/hook dispatch was tested.                                                                                                       |
| 5 — Enforceability & dogfooding  | Kit workflows, release checklist, overlay template, enforcement matrix, adopter verification evidence, and regression suites.                   | Reference checks and limitations are explicit. The adopter retained CM0 with CI paused; AEP and inline boundary/ADR gates were not activated there. The adopter PR reported no GitHub status checks.                                          |
| 6 — Theory & architecture corpus | Architecture README, decision framework, style matrix, taxonomy §C, and selected RAG notes `QUALITY_ATTRIBUTES.md` and `STREAMING_REACTIVE.md`. | Measurable quality-attribute scenarios, trade-offs, sensitivity points, and hybrid boundaries are present in the selected material. No material theory-bridge gap was found; this is not a review of every RAG note or a security assessment. |
| 7 — Red-team retest              | Three drift/bypass scenarios below, checked against current regression tests and the pinned adopter copy.                                       | All three scenarios were detected by the referenced checks; no new open High finding.                                                                                                                                                         |

**Step 1 findability:**

- High-risk boundary/contract change: `constitution/AI_ENFORCEMENT.md` and `ci/ARCHITECTURE_GATES.md`.
- ADR template and required content: `adr/ADR_TEMPLATE.md`.
- Hybrid architecture guidance: `architecture/ARCHITECTURE_DECISION_FRAMEWORK.md` §6a.
- Schema evolution/versioning: `architecture/rag/SCHEMA_EVOLUTION_AND_VERSIONING.md`; kit release-version semantics are separately in `VERSIONING.md`.
- Non-interactive/timeout expectations: `constitution/AI_RULES.md` §6.2 and `constitution/AI_ENFORCEMENT.md` §2.1.

**Step 2 consistency:** A-54 was the only new material release-status contradiction found. Normative/advisory separation and G/CM terminology remained consistent across the reviewed paths.

**Step 3 enforceability:** The review checked selected-import byte/inventory verification, AEP declaration structure, boundary and ADR gate inputs, D3 local-link evidence, and the distinction between workflow runs and required branch checks. The upstream branch is not protected. The adopter's CM0 posture does not claim its optional CI workflows are active.

**Step 4 theory:** The selected quality-attribute note connects measurable scenarios to tactics, architecture, tests, and enforcement. The streaming note states its backpressure, ordering, idempotency, and schema-evolution risks; the framework and matrix define where hybrid patterns apply. No missing theory bridge was found in this bounded selection.

**Step 5 drift/bypass scenarios:**

| Scenario                                                                                                      | How it could slip through                                                                              | Detection and control                                                                                                                                                                                                                                                                                                       | Result                                                                                    |
| ------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| A copied snapshot looks pinned but an imported file is locally edited, removed, or added.                     | A reviewer trusts the manifest label without comparing the selected file inventory and bytes.          | The fresh adopter `--check` passed for 170 files. `ci/bundle_tests/test_import_bundle.py::test_missing_changed_extra_and_symlink_target_fail_read_only_verification` covers missing, changed, extra, and symlinked entries. Keep the read-only comparison tied to the exact source SHA.                                     | Detected; clean adopter copy verified.                                                    |
| A PR appears to contain an AEP because an example or malformed fence contains AEP-like text.                  | A text search mistakes quoted examples or incomplete declarations for an authoritative, complete plan. | `ci/tests/test_validate_aep.py::test_fenced_examples_are_not_authoritative_declarations_or_markers` and `::test_supported_fences_validate_identical_good_and_bad_payloads` exercise examples and supported declaration forms. Use the validator only when that optional gate is adopted; semantic authority remains review. | Detected by the reference validator tests; the adopter did not activate this gate at CM0. |
| A boundary/ADR change appears compliant after its source is missing or its existing numbered ADR was deleted. | A shallow or presence-only check accepts invalid inputs or treats deletion as decision evidence.       | `ci/gate_tests/test_reference_gates.py::test_python_missing_empty_invalid_and_symlinked_sources_fail` and `::test_deleted_numbered_adr_does_not_satisfy_gate` exercise negative inputs; valid boundary/ADR controls are in the same suite.                                                                                  | Detected by the reference gate tests; the adopter did not activate these gates at CM0.    |

### A-54 — Release documentation still said the tagged adopter cycle was pending

- **ID**: A-54
- **Severity**: Medium
- **Category**: contradiction
- **Evidence**: `README.md` said stable promotion “still requires one tagged adopter cycle”; the `CHANGELOG.md` `v0.3.3` entry said it “keeps stable promotion pending the tagged adopter cycle and release audit”; the `VERSIONING.md` `v0.3.3` row said “adopter cycle and release audit remain pending”; `usage/FIX_PLAN.md` said “the tagged downstream adopter cycle remains open.” These statements contradicted the verified tagged adopter evidence and its `v0.3.3` pin.
- **Impact**: Maintainers could treat a completed precondition as outstanding or make a release decision from conflicting status records.
- **Fix proposal**: Align the current README, version mapping, changelog, release checklist, fix plan, and audit report with the verified adopter and audit status; keep stable manifest promotion and publication separate.
- **Verification**: The adopter manifest pins `0fd5ff4`, the exact `v0.3.3` source; the importer verified 170 files. Downstream repository and commit identifiers are omitted from this public report. The audit suites and adopter checks below passed.
- **Status**: Resolved in this audit.

**Verification evidence:**

- `timeout 60s python3 -m unittest discover -s ci/tests -q` — 18 tests, OK.
- `timeout 60s python3 -m unittest discover -s ci/gate_tests -q` — 250 tests, OK; includes the pinned yq v4.44.3 and offline lychee v0.24.2 canaries. Offline link checks do not establish remote URL health.
- `KIT_MANIFEST_JSON=<temporary PyYAML conversion> timeout 60s python3 -m unittest discover -s ci/bundle_tests -q` — 36 tests, OK; two expected `FAIL: disk full` diagnostics came from rollback-failure fixtures.
- Pinned importer `--check` on the downstream adopter snapshot against source `0fd5ff420b5e38112121f022e048555a7655a54f` — PASS, 170 files; adopter repository and commit identifiers omitted.
- On the adopter's tested merge target (repository and commit identifiers omitted): `make test` — 618 passed, 5 skipped, 3 deselected; `make bench-smoke` — `success=True`; `make lint` — Ruff passed. One Starlette/httpx deprecation warning remains. These downstream checks were reported for the adoption and were not rerun in this upstream checkout.
- `gh api repos/rhemzal/AI_governance/branches/main/protection` — HTTP 404, “Branch not protected”; `gh release list` returned no `v0.3.3` GitHub Release.
- `git diff --check` and local-link verification are run on the audit documentation change.

**Limitations:** No live GitHub event was dispatched; the upstream branch is unprotected; no native adopter IDE skill/hook activation was tested. Standalone local yq/lychee binaries were unavailable. The pinned tool canaries ran in `ci/gate_tests`, while PyYAML supplied the manifest JSON for the bundle suite. External hub URLs were not checked. The adopter's optional AEP and inline gate workflows remained paused at CM0.

**Release disposition:** The tagged adopter-cycle, applicable importer, bundle-stability, and post-adopter audit preconditions are complete. Stable manifest `1.0` promotion, a stable tag, and a GitHub Release were not performed or authorized.

## Targeted adoption/enforceability follow-up — 2026-12-02

**Scope:** Targeted Steps 2–3 from `usage/AUDIT_PLAYBOOK.md`: consistency between CI maturity guidance and the enforcement matrix; PR event/path triggers; waiver and D5 evidence checks; and workflow permissions. The audit stopped after identifying eleven distinct, evidence-backed findings, meeting the requested minimum. This is not a full release audit.

**Audit basis:** Clean `main` at `d6268ea2543b533f464507c1af7279ec018e6c61`. Reviewed the relevant adoption guidance, matrix, workflows, and regression fixtures. No implementation, policy, or workflow behavior was changed.

**Outcome (at audit time):** A-43–A-53 were open. Static workflow analysis and disposable fixtures were used; no live GitHub event or token-permission setting was inspected. Existing tests passing does not close these gaps.

## Remediation follow-up — 2026-12-02

**Result:** A-43–A-53 are implemented and regression-verified in the current worktree. Documentation-only findings were reconciled against the existing matrix and contract; workflow behavior changes were covered by failing-first regression tests.

**Verification:** `timeout 60s python3 -m unittest discover -s ci/gate_tests -v` — 249 tests, OK; `timeout 60s python3 -m unittest discover -s ci/tests -v` — 18 tests, OK; `timeout 60s python3 -m unittest discover -s ci/gate_tests -p 'test_local_links.py' -v` — 1 test, OK; `git diff --check` — OK.

**Limitations:** No live GitHub event was dispatched and no repository/organization settings were inspected. The workflow now declares `contents: read` and disables persisted checkout credentials; this verifies the checked-in workflow contract, not external settings.

### Bounded follow-up — D5 paths containing spaces — 2026-12-02

- **Scope:** Only D5 new-document path parsing in the doc-hygiene workflow, its regression fixture, and the PR template field instructions. No other audit areas were reopened.
- **Finding:** The final review identified that splitting the PR field on whitespace rejected a valid repository-relative path such as `usage/user guide.md`.
- **Acceptance:** An exact linked path containing spaces passes; existing near-match paths remain rejected; comma-separated multiple paths continue to work.
- **Repair evidence:** The new integration fixture failed before the workflow change with `D5 review does not list exact new documentation path: usage/user guide.md`. The parser now splits only on list delimiters, and the template states that spaces within paths are preserved.
- **Verification:** The focused space-path test passed; all three focused D5 path tests passed; `timeout 60s python3 -m unittest discover -s ci/gate_tests -q` — 250 tests, OK; `git diff --check` — OK.
- **Review:** Independent review of the bounded diff found no Critical, Important, or Minor issues within scope.
- **Disposition:** Resolved in the current worktree. The bounded check ended after its explicit acceptance cases; it did not search for a target number of additional findings.

### A-43 — Concurrency example assumes the default branch is named `main`

- **ID**: A-43
- **Severity**: Medium
- **Category**: portability
- **Evidence**: `usage/CI_MINIMUM_ADOPTION.md:78-85` says not to cancel runs on the “main/default branch,” but its expression protects only `refs/heads/main`.
- **Impact**: In a repository whose default branch is `master`, `trunk`, or another name, the example evaluates `cancel-in-progress` to true for that default branch and may cancel its in-progress run.
- **Fix proposal**: Compare against the repository's configured default branch rather than a hard-coded branch name.
- **Verification**: Exercise the expression with `main`, `master`, a custom default branch, and a feature branch; only the feature branch should be cancellable.
- **Status**: Resolved in documentation; simulated `main`, `master`, a custom default branch, and a feature branch; local link and diff checks passed.

### A-44 — CM3 summary overstates T2 and T4 as required

- **ID**: A-44
- **Severity**: Medium
- **Category**: contradiction
- **Evidence**: `usage/CI_MINIMUM_ADOPTION.md:66-68` labels CM3 risk signals “required when stable” and lists T2 and T4. `usage/ENFORCEMENT_MATRIX.md:43,45` and `usage/ADOPTION_ENFORCEMENT_CONTRACT.md:48` classify both signals as advisory.
- **Impact**: Adopters may mistake advisory coverage/flakiness signals for required CM3 gates or apply a stricter maturity contract than the matrix defines.
- **Fix proposal**: Clarify that T2/T4 remain advisory at CM3, or intentionally promote the policy consistently across the matrix and contract.
- **Verification**: Compare the CM3 summary, matrix, and contract; each must state the same T2/T4 status.
- **Status**: Resolved in documentation; CM3 T2/T4 statements now agree with the enforcement matrix and adoption contract.

### A-45 — CM3 summary omits A3's Governance Level threshold

- **ID**: A-45
- **Severity**: Medium
- **Category**: contradiction
- **Evidence**: `usage/CI_MINIMUM_ADOPTION.md:67` says “ADR required on governance paths (A3)” without qualification. `usage/ENFORCEMENT_MATRIX.md:48` and `usage/ADOPTION_ENFORCEMENT_CONTRACT.md:47` specify G3 warning and G4 required/blocking.
- **Impact**: The CM3 summary can be read as requiring an ADR at every Governance Level, contradicting the documented G3/G4 threshold and the repaired A3 rule.
- **Fix proposal**: Qualify the summary with the G3 warning and G4 required/blocking behavior.
- **Verification**: G3 and G4 scenarios agree across `CI_MINIMUM_ADOPTION.md`, the matrix, the contract, and `ci/ARCHITECTURE_GATES.md`.
- **Status**: Resolved in documentation; G3 warning and G4 ADR/blocking thresholds now agree across the adoption references.

### A-46 — AEP advisory skips high-risk documentation-only changes

- **ID**: A-46
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `.github/workflows/aep-advisory.yml:8-15` ignores all `**.md`, `governance/**`, and workflow-only changes. The AEP requirement applies to HIGH-risk work (`constitution/AI_ENFORCEMENT.md:32-42`, `usage/AEP_VALIDATION.md` applicability section), and canonical governance/policy files are explicitly high-risk in `AGENTS.md:70-76`.
- **Impact**: A PR changing only a canonical governance or agent-policy document can bypass the AEP advisory even though the change can be high-risk.
- **Fix proposal**: Replace blanket documentation exclusions with narrower exclusions that preserve advisory scheduling for normative and other high-risk paths.
- **Verification**: A governance-only high-risk fixture schedules the advisory; a routine documentation-only control retains the intended low-noise behavior.
- **Status**: Implemented and regression-verified; full gate suite passed. No live GitHub event was dispatched.

### A-47 — AEP advisory does not rerun after PR-body edits

- **ID**: A-47
- **Severity**: Low
- **Category**: workflow parity
- **Evidence**: `.github/workflows/aep-advisory.yml:7-8` subscribes to `opened`, `synchronize`, and `reopened` only, while its validation step reads the current PR body at lines 54-58. A body-only edit does not produce a subscribed event.
- **Impact**: Adding or correcting an AEP in the PR description leaves the advisory status stale or absent until another subscribed event occurs.
- **Fix proposal**: Subscribe to `edited` and add a regression check for the activity types.
- **Verification**: A body-only edit schedules validation against the current PR body; the starter/reference event set remains aligned.
- **Status**: Implemented and regression-verified; full gate suite passed. No live GitHub event was dispatched.

### A-48 — Waiver advisory does not rerun after PR-body edits

- **ID**: A-48
- **Severity**: Low
- **Category**: workflow parity
- **Evidence**: `.github/workflows/governance-waiver-advisory.yml:6-7` subscribes to `opened`, `synchronize`, `reopened`, and `labeled`, but the job reads `github.event.pull_request.body` at lines 19-24. `edited` is absent.
- **Impact**: After a waiver label is applied, correcting or completing its PR-body fields does not refresh the check result.
- **Fix proposal**: Add `edited` to the trigger and assert it in the existing advisory workflow regression suite.
- **Verification**: Editing waiver fields after label application schedules a fresh check.
- **Status**: Implemented and regression-verified; full gate suite passed. No live GitHub event was dispatched.

### A-49 — D5 review evidence does not rerun after PR-body edits

- **ID**: A-49
- **Severity**: Medium
- **Category**: test reachability
- **Evidence**: `.github/workflows/doc-hygiene.yml:7` declares `pull_request` without explicit activity types, while the D5 step reads the PR body at lines 182-190. GitHub's default pull-request activity set does not include `edited`; the existing DOC DELTA regression explicitly requires that event at `ci/gate_tests/test_advisory_evidence.py:195-201`.
- **Impact**: A corrected D5 review section can remain failed or stale because the body edit alone does not schedule the workflow.
- **Fix proposal**: Declare PR activity types including `edited` and add a D5 trigger regression.
- **Verification**: A body-only edit schedules doc-hygiene and evaluates the updated D5 section.
- **Status**: Implemented and regression-verified; full gate suite passed. No live GitHub event was dispatched.

### A-50 — Waiver checker omits the required PR/issue link

- **ID**: A-50
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `usage/GOVERNANCE_WAIVERS.md:24-42` makes the PR/issue link a required field and includes it in the template. The workflow's `required` tuple at `.github/workflows/governance-waiver-advisory.yml:30-35` checks only Gate ID, Owner, Expiration, and Compensating control. A disposable run with the PR/issue field omitted exited 0 without a warning.
- **Impact**: The advisory silently accepts a waiver record missing a field the guide says every waiver must include.
- **Fix proposal**: Add the PR/issue link to the required-field validation and cover empty/placeholder values.
- **Verification**: Missing or placeholder PR/issue fields warn; a populated field does not.
- **Status**: Implemented and regression-verified; missing and placeholder PR/issue values warn, and a populated link remains quiet.

### A-51 — Waiver checker accepts expired dates

- **ID**: A-51
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `.github/workflows/governance-waiver-advisory.yml:71-76` accepts any date parsed by `date.fromisoformat` without comparing it with the current date. A disposable run with `Expiration: 2000-01-01` exited 0 without a warning. The current populated fixture also tests only date syntax (`ci/gate_tests/test_advisory_evidence.py:216-224`).
- **Impact**: An already expired exception is presented as a valid waiver, despite the guide defining waivers as time-boxed and requiring expired rows to be closed (`usage/GOVERNANCE_WAIVERS.md:5,46`).
- **Fix proposal**: Warn when the expiration is before today, with an explicit policy for a same-day expiration.
- **Verification**: Past, same-day, and future dates produce the documented outcomes.
- **Status**: Implemented and regression-verified; past dates warn, while today and future dates remain valid through the stated date.

### A-52 — D5 accepts a near-match instead of the exact new-document path

- **ID**: A-52
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: The D5 step at `.github/workflows/doc-hygiene.yml:291-294` checks `doc not in listed`, a substring test. A disposable Git fixture added and linked `usage/guide.md`, listed `usage/guide.md-extra` in the PR body, and the step exited 0 with a PASS message.
- **Impact**: A near-match or longer unrelated path can satisfy the D5 requirement without listing the exact new document.
- **Fix proposal**: Parse the field into discrete paths and compare exact normalized values.
- **Verification**: The exact path passes; prefix, suffix, and unrelated-path near-matches fail.
- **Status**: Implemented and regression-verified; exact paths pass and prefix, suffix, and unrelated-path near-matches fail.

### A-53 — Doc-hygiene relies on inherited token permissions while executing PR tests

- **ID**: A-53
- **Severity**: Medium
- **Category**: least privilege
- **Evidence**: `.github/workflows/doc-hygiene.yml` has no workflow- or job-level `permissions:` declaration. It checks out the PR tree at lines 34-37 and runs `ci/gate_tests` from that tree at line 58; checkout does not disable persisted credentials. The effective token scope therefore depends on repository/organization defaults, which were not inspected.
- **Impact**: Where those defaults grant more than read access, PR-controlled test code runs with unnecessarily broad token authority.
- **Fix proposal**: Declare the minimum required token permissions (expected `contents: read`) and set `persist-credentials: false` unless a documented step needs the credential.
- **Verification**: Workflow configuration grants no write permissions; the test suite still passes with read-only checkout access and no persisted credential.
- **Status**: Implemented and regression-verified; the workflow grants only `contents: read` and disables checkout credential persistence. External repository/organization settings were not inspected.

## Focused CI consistency and enforceability audit — 2026-12-01

**Scope:** Targeted Steps 2–3 from `usage/AUDIT_PLAYBOOK.md`: gate definitions and maturity mapping, workflow triggers and path classification, copyable test/boundary starters, and the Tier C commit-hook install path. This is not a full release audit.

**Audit basis:** Clean `main` at `fe8f175`. Reviewed `ci/*_GATES.md`, the enforcement matrix and adoption contract, relevant workflow and starter sections, the acceptance runner, and the opt-in installer. No runtime, workflow, or normative gate implementation was changed.

**Outcome:** Ten new findings, A-33–A-42, are open. A residual A3 wording conflict reopens A-09. The active fix plan therefore has eleven open items, exceeding the requested minimum without counting historical findings marked addressed. Findings concern distinct controls and installer/documentation routes; no findings were added merely to meet the target.

| Area                     | Evidence reviewed                                                                                     | Result                                                                                                                                                                       |
| ------------------------ | ----------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Gate timing and action   | `ci/ARCHITECTURE_GATES.md`, `usage/ENFORCEMENT_MATRIX.md`                                             | A2's unqualified block action conflicts with its G/CM advisory timing; A3 retains an unqualified ADR requirement after its conditional G3/G4 action.                         |
| D5 reference enforcement | `ci/DOC_GATES.md`, the D5 step in `.github/workflows/doc-hygiene.yml`                                 | The workflow checks links only for new `usage/` and `architecture/` Markdown; it does not cover the gate's other documentation locations or overlap-justification condition. |
| DOC DELTA behavior       | `.github/workflows/doc-delta-advisory.yml`, starter §7                                                | The kit omits `edited`, suppresses governance/CI implementation paths, and its “promote via overlay” wording does not change the advisory job's exit behavior.               |
| Regression reachability  | `.github/workflows/doc-hygiene.yml`, `ci/gate_tests/`                                                 | The job runs the acceptance-runner tests when triggered, but changing the runner alone does not match its path filters.                                                      |
| Starter gates            | Starter §§2–3 and their normative gates                                                               | Both copyable examples return success without running the named test or boundary check.                                                                                      |
| Tier C installer         | `OPT_IN_STACK.md`, `install-opt-in-stack.sh`, `install-and-project.sh`, projected hook and hook tests | The installed upstream runtime is not patched with the local Copilot-trailer behavior documented by the kit.                                                                 |

### A-09 — A3 still has an unqualified ADR requirement (reopened residual)

- **ID**: A-09
- **Severity**: Medium
- **Category**: contradiction
- **Evidence**: `ci/ARCHITECTURE_GATES.md:49-61` says A3 is recommended at G3 and mandatory at G4, and its failure action warns without blocking at G3 but blocks at G4. The following condition nevertheless says to “require an ADR” for every PR changing boundaries, layering, or cross-cutting patterns, without preserving that distinction. `usage/ENFORCEMENT_MATRIX.md:48` confirms `Rec G3; Mand G4`.
- **Impact**: G3 work can be treated as unconditionally requiring an ADR despite the gate's stated recommendation and non-blocking action. This is a residual of A-09, whose previous repair recorded the G4 block threshold but did not qualify this final rule.
- **Fix proposal**: Qualify the final rule by governance level and align it with the G3 warning/G4 blocking action.
- **Verification**: Review explicit G3 and G4 examples against the gate and matrix; a G3 example must not be blocked while a G4 example must require the ADR.
- **Status**: Reopened; no gate text was changed in this audit.

### A-33 — Opt-in installer does not preserve the documented Copilot trailer hook

- **ID**: A-33
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `governance/experimental/spec_gates/OPT_IN_STACK.md:100` promises that the projected commit-msg hook removes Copilot's exact co-author trailer. The opt-in installer invokes `install-and-project.sh` (`install-opt-in-stack.sh:461`); that script replaces the `gates` extension from the pinned upstream v0.5.1 release and runs its `project.sh` (`install-and-project.sh:10,53,67`), with no patch step for the Copilot behavior. The checked-in projected hook contains the custom removal at `.specify/extensions/gates/runtime/hooks/git/commit-msg:23-60`, and `ci/gate_tests/test_commit_msg_hook.py:50-62` tests that projection directly, not the install-and-project flow.
- **Impact**: An adopter following the documented install can receive a hook without the behavior the docs and the projected-hook regression describe, leaving the original commit-message conflict in place.
- **Fix proposal**: Apply and verify the reviewed local hook patch as part of the install/projection flow, or remove the promise and make the required post-projection patch an explicit, tested step.
- **Verification**: Run the real installer in an isolated fixture or add a deterministic projection test proving the installed hook strips only the exact Copilot trailer and preserves other message content.
- **Status**: Open; no downstream installation was run.

### A-34 — Opt-in documentation reports obsolete acceptance outcomes

- **ID**: A-34
- **Severity**: Medium
- **Category**: documentation drift
- **Evidence**: `governance/experimental/spec_gates/OPT_IN_STACK.md:74-75` says the runner writes `VERIFIED` or `BLOCKED`. The current runner writes `Task outcome: NOT ASSESSED` and separately records the command as `PASS` or `FAIL` (`ci/run_task_acceptance_check.sh:212,223`). A passing run with `TASK_ACCEPTANCE_CMD="printf 'ok\\n'"` exited 0 and produced those two distinct lines.
- **Impact**: An adopter can mistake command execution status for the task-level outcome, the exact distinction the runner now enforces.
- **Fix proposal**: Update the opt-in instructions to describe `NOT ASSESSED` and the separate command status, matching `usage/AI_RUN_EVIDENCE.md`.
- **Verification**: Run the documented command with passing and failing explicit commands; confirm the docs accurately describe both generated records and exit codes.
- **Status**: Closed on 2026-12-12 against the 2026-12-01 repair. At audit time this was Open and the runner was not changed in that pass. `usage/FIX_PLAN.md` marks A-34 Verified. `governance/experimental/spec_gates/OPT_IN_STACK.md` now records `Task outcome: NOT ASSESSED` separately from `Acceptance command status: PASS` or `FAIL`. The evidence bullet above is the guide text from when the finding was opened.

### A-35 — D5 implementation covers only part of its documented scope

- **ID**: A-35
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `ci/DOC_GATES.md:80-84` applies D5 to new documentation files generally and includes both missing navigation links and overlapping topics without consolidation justification. The workflow at `.github/workflows/doc-hygiene.yml:180-199` examines only newly added Markdown under `usage/` and `architecture/`, and checks only for a basename link in three indexes. Running that exact step in disposable Git fixtures returned 0 for unlinked `ci/NEW.md`, `constitution/NEW.md`, and root `NEW.md`, but failed for unlinked `usage/NEW.md`.
- **Impact**: A new document outside those two directories, or an overlapping document without a consolidation justification, passes the kit's claimed D5 error gate.
- **Fix proposal**: Either narrow the normative gate to the implemented scope and define the overlap-review route, or expand the workflow and add evidence for both D5 conditions.
- **Verification**: Add benign linked and violating unlinked/overlap fixtures across every in-scope documentation directory; ensure the workflow result matches the declared D5 policy.
- **Status**: Closed on 2026-12-12 against the 2026-12-01 repair. At audit time this was Open and the workflow was not changed in that pass. `usage/FIX_PLAN.md` marks A-35 Verified. `ci/DOC_GATES.md` now scopes D5 to repository-owned Markdown, including `ci/`, `constitution/`, `governance/`, and `research/`. The evidence bullet above is the workflow text from when the finding was opened. On 2026-12-12, `python3 -m unittest -q ci.gate_tests.test_doc_hygiene_blocks ci.gate_tests.test_advisory_evidence ci.gate_tests.test_reference_gates` passed 67 tests. That run does not rediscover a live pull request.

### A-36 — DOC DELTA advisory does not rerun on body-only edits

- **ID**: A-36
- **Severity**: Low
- **Category**: workflow parity
- **Evidence**: The kit workflow subscribes to `opened`, `synchronize`, and `reopened` only (`.github/workflows/doc-delta-advisory.yml:8`), while the starter includes `edited` (`usage/CI_STARTER_WORKFLOWS.md:364`). The workflow comment claims PR description edits use `synchronize after a push` (`doc-delta-advisory.yml:3`), but a description-only edit does not involve a push.
- **Impact**: A corrected or newly populated DOC DELTA section does not trigger a fresh advisory run after a body-only edit, leaving the displayed check result stale or absent.
- **Fix proposal**: Subscribe to `edited` and keep the event set aligned with the starter.
- **Verification**: Compare the kit and starter event lists; a body-only PR edit must schedule the advisory without requiring a source push.
- **Status**: Closed on 2026-12-12 against the 2026-12-01 repair. At audit time this was Open and no live GitHub event was dispatched. `usage/FIX_PLAN.md` marks A-36 Verified. `.github/workflows/doc-delta-advisory.yml` and the starter both include `edited` in `pull_request` types. The evidence bullet above is the event list from when the finding was opened. The 67-test run recorded under A-35 includes `test_advisory_evidence`. Live GitHub dispatch was not repeated.

### A-37 — DOC DELTA skips behavior-bearing governance and workflow changes

- **ID**: A-37
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `.github/workflows/doc-delta-advisory.yml:9-14` excludes all `governance/**` and `.github/workflows/**` changes at workflow-trigger level; lines 41-44 also classify both prefixes as documentation-only. The actual advisory run block, invoked against a governance installer-only change with an empty PR body, exited 0 with “Doc-only or governance-workflow change; DOC DELTA not required.” D2 applies when behavior changes affect public contracts, boundaries, or interface usage (`ci/DOC_GATES.md:20-35`); governance installers and CI workflows can change those behaviors.
- **Impact**: Behavior-changing installer or gate-workflow edits can bypass the DOC DELTA evidence route entirely.
- **Fix proposal**: Do not blanket-exempt execution-bearing governance and workflow files. Define a narrow list of genuinely documentation-only paths, or require an explicit review route for these changes.
- **Verification**: Add governance-installer and gate-workflow-only change scenarios with an empty DOC DELTA; each must trigger the declared evidence action. Retain a benign documentation-only control.
- **Status**: Closed on 2026-12-12 against the 2026-12-01 repair. At audit time this was Open and the governance-only bypass had been reproduced. `usage/FIX_PLAN.md` marks A-37 Verified. `doc-delta-advisory.yml` now ignores only Markdown, `docs/`, `usage/`, and `adr/`; its comment keeps workflow and governance code in scope. The evidence bullet above is the exemption from when the finding was opened. The 67-test run recorded under A-35 includes this workflow's advisory block.

### A-38 — Acceptance-runner changes do not trigger their regression suite

- **ID**: A-38
- **Severity**: Medium
- **Category**: test reachability
- **Evidence**: `.github/workflows/doc-hygiene.yml:8-20` lists specific `ci/` paths and `ci/gate_tests/**`, but not `ci/run_task_acceptance_check.sh` or `ci/uncommitted_diff_identity.py`. The workflow runs the acceptance regressions at lines 55-56 only when the workflow itself is triggered. A change to either runner source alone therefore matches none of the listed `ci/` paths.
- **Impact**: A regression in the acceptance evidence producer can merge without the suite that checks its output being run by the kit's PR workflow.
- **Fix proposal**: Add the acceptance runner and its identity helper to the workflow trigger paths, and review other gate implementation files against their test-trigger coverage.
- **Verification**: Exercise a PR changing each runner source alone and confirm `doc-hygiene` schedules and runs `test_workflow_acceptance.py`.
- **Status**: Closed on 2026-12-12 against the 2026-12-01 repair. At audit time this was Open and no workflow run was dispatched. `usage/FIX_PLAN.md` marks A-38 Verified. `.github/workflows/doc-hygiene.yml` now triggers on `ci/run_task_acceptance_check.sh` and `ci/uncommitted_diff_identity.py`. The evidence bullet above is the path list from when the finding was opened. The 67-test run recorded under A-35 does not include a live Actions dispatch.

### A-39 — A2 failure action ignores its stated applicability thresholds

- **ID**: A-39
- **Severity**: Medium
- **Category**: contradiction
- **Evidence**: A2 is recommended at G2, mandatory at G3, and Advisory CM2 (`ci/ARCHITECTURE_GATES.md:34-39`; `usage/ENFORCEMENT_MATRIX.md:47`). Its failure action nonetheless says “Block merge” without saying whether this applies only at G3+ or after an adopter promotes the advisory gate.
- **Impact**: Maintainers and adopters cannot tell whether an A2 violation at recommended G2/advisory CM2 blocks a merge or is a review recommendation.
- **Fix proposal**: Qualify the failure action by G/CM timing and explicitly state what an adopter must declare before making the check blocking.
- **Verification**: Compare G2, G3, and CM2-advisory scenarios across the gate, matrix, and adoption contract; each must produce one consistent action.
- **Status**: Closed on 2026-12-12 against the 2026-12-01 repair. At audit time this was Open and no policy wording was changed in that pass. `usage/FIX_PLAN.md` marks A-39 Verified. `ci/ARCHITECTURE_GATES.md` now says a G2 A2 miss warns and does not block merge, and that the default CM2 status is advisory until the adopter changes both policy and workflow behavior. The evidence bullet above is the failure action from when the finding was opened.

### A-40 — T1 starter returns success without running tests

- **ID**: A-40
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `usage/CI_STARTER_WORKFLOWS.md:69-84` names the job `deterministic-tests` but its `run` block only prints instructions to use a repo-local command. Executing the block returned 0 without invoking any test command. T1 is Required CM1 (`ci/TEST_GATES.md:12-25`; `usage/ENFORCEMENT_MATRIX.md:42`).
- **Impact**: An adopter can copy the named required job and receive a green status despite running no tests.
- **Fix proposal**: Make the unconfigured starter fail closed or clearly label it as a non-enforcing placeholder that cannot be made required until an actual command is supplied.
- **Verification**: The unconfigured job must fail; a configured repo-local test command must run and preserve its exit status.
- **Status**: Closed on 2026-12-12 against the 2026-12-01 repair. At audit time this was Open and the starter was not changed in that pass. `usage/FIX_PLAN.md` marks this finding Verified. The starter placeholder now exits 2 for an empty command, `REPLACE_WITH_*`, `true`, `:`, and `exit 0`. The evidence bullet above is the starter text from when the finding was opened. The 67-test run recorded under A-35 includes `test_reference_gates`.

### A-41 — A1 starter exits successfully without checking boundaries

- **ID**: A-41
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `usage/CI_STARTER_WORKFLOWS.md:87-108` prints ecosystem suggestions, comments out its only sample check, then executes `exit 0`. Running the block returned 0 without a boundary check. A1 is Required CM2 when tooling exists (`ci/ARCHITECTURE_GATES.md:12-31`; `usage/ENFORCEMENT_MATRIX.md:46`).
- **Impact**: An adopter can configure a green `boundary-integrity` required status that does not enforce A1.
- **Fix proposal**: Make the unconfigured job fail closed or make its explicitly non-enforcing placeholder status impossible to confuse with an adopted gate; retain an example that runs an actual check.
- **Verification**: An unconfigured job must not pass; a forbidden-boundary fixture must fail and an allowed-boundary control must pass.
- **Status**: Closed on 2026-12-12 against the 2026-12-01 repair. At audit time this was Open and the starter was not changed in that pass. `usage/FIX_PLAN.md` marks this finding Verified. The starter placeholder now exits 2 for an empty command, `REPLACE_WITH_*`, `true`, `:`, and `exit 0`. The evidence bullet above is the starter text from when the finding was opened. The 67-test run recorded under A-35 includes `test_reference_gates`.

### A-42 — Overlay alone cannot promote the DOC DELTA warning to a failing check

- **ID**: A-42
- **Severity**: Medium
- **Category**: adoption contract
- **Evidence**: Starter §7 says CM2+ adopters may promote the warning to `exit 1` “via overlay” (`usage/CI_STARTER_WORKFLOWS.md:356-358`). The documented kit workflow only prints a GitHub warning after the check and exits 0 (`.github/workflows/doc-delta-advisory.yml:89-91`); an overlay declaration does not alter that shell behavior.
- **Impact**: An adopter can declare the gate required in its overlay while the CI job still reports success when DOC DELTA is missing.
- **Fix proposal**: State that the overlay records the policy decision but the adopter must also change/adapt the workflow to fail, or provide an explicit parameterized implementation that enforces the declared mode.
- **Verification**: With no DOC DELTA, advisory mode must warn and pass; promoted mode must fail. Confirm the overlay instructions explain the required wiring.
- **Status**: Closed on 2026-12-12 against the 2026-12-01 repair. At audit time this was Open and no adopter overlay or CI configuration was changed in that pass. `usage/FIX_PLAN.md` marks A-42 Verified. The starter now says an overlay declaration alone does not change CI behavior, and `DOC_DELTA_MODE: required` fails when evidence is missing. The evidence bullet above is the starter text from when the finding was opened. The 67-test run recorded under A-35 includes `test_advisory_evidence`.

**Verification evidence:** The exact D5 run block was exercised in disposable Git repositories: unlinked new `ci/`, `constitution/`, and root Markdown files returned 0; unlinked `usage/NEW.md` returned 1. The actual DOC DELTA check block returned 0 for a governance-installer-only change and an empty PR body. The acceptance runner with a passing `printf 'ok\\n'` command exited 0 and wrote `Task outcome: NOT ASSESSED` plus `Acceptance command status: PASS`. The starter §2 and §3 shell blocks both returned 0 while only printing placeholder guidance. `timeout 120s python3 -m unittest discover -s ci/gate_tests -p 'test_advisory_evidence.py' -v` — 7 tests passed; `timeout 120s python3 -m unittest discover -s ci/gate_tests -p 'test_workflow_acceptance.py' -v` — 23 tests passed. These existing tests do not close the newly recorded gaps.

**Limitations:** No downstream opt-in installation, live GitHub event/branch-protection behavior, IDE hook dispatch, or full gate suite was run. Workflow trigger and install-flow findings are based on the checked-in definitions and projections; their downstream effects remain to be verified with the listed acceptance scenarios. This is a focused consistency/enforceability review, not a release-readiness audit.

### Repair follow-up — 2026-12-01

**Disposition:** A-09 and A-33–A-42 are implemented and regression-verified in the current worktree. This is not a commit, merge, or released-tree attestation.

**Process record:** This task resumed from a conversation summary and the existing `FIX_PLAN.md`; no explicit READY AEP was recorded before implementation. That misses the pre-execution planning requirement in `constitution/AI_ENFORCEMENT.md` §1.1 and method evidence in `constitution/AI_RULES.md` §6.5. This cannot be corrected retroactively; the current scope, acceptance evidence, and limitation are recorded here.

**Closure AEP (READY; covers only remaining work):** Objective: verify the completed A-09/A-33–A-42 repair set and close the record without publishing it. Scope: current worktree changes and the existing regression suite. Steps: obtain one independent whole-change review, then rerun the documented gate suite on the final tree. Acceptance: no unresolved Critical/Important review finding and the suite exits 0; any required fix stays within this authorized repair set and gets a failing regression first. Repair budget: one bounded fix pass, followed by the same full suite. No commit, push, merge, or external mutation is authorized.

- A-09/A-39: A2/A3 failure semantics now distinguish G2/G3/G4 outcomes and adopter CM2 advisory behavior. ADR-0021 records the thresholds and preserves the stricter kit maintainer dogfood contract.
- A-33/A-34: The opt-in installer patches the pinned trailer hook fail-closed and idempotently; the guide separates task assessment from command execution results.
- A-35/A-38: D5 covers repo-owned Markdown across the documented scope, requires an inline Markdown link whose target resolves to the new document (not just a filename mention), checks structured review evidence, and regression triggers include the acceptance runner and identity helper.
- A-36/A-37: DOC DELTA reruns on PR-body edits and includes governance/workflow implementation paths.
- A-40/A-41: The T1/A1 starter blocks fail closed without configured commands and propagate actual command results.
- A-42: DOC DELTA defaults to advisory; `DOC_DELTA_MODE=required` fails on missing evidence and passes with populated evidence. Empty and unsupported values fail closed. Overlay policy and workflow mode must be kept aligned.

**TDD and review-fix evidence:**

- Before implementing the A-42 mode, `timeout 60s python3 -m unittest ci.gate_tests.test_advisory_evidence -v` produced four expected subtest failures: both kit and starter blocks ignored required mode and accepted an invalid mode. The same command then passed all 11 tests.
- Independent review found D5 accepted a plain-text basename. The new negative fixture failed before the link parser change because the gate returned 0 for a bare mention. The first implementation run also exposed three positive fixtures that depended on basename matching; those fixtures were changed to real relative Markdown links. `timeout 60s python3 -m unittest ci.gate_tests.test_doc_hygiene_blocks -v` then passed all 21 tests with a real Markdown-link control.
- Independent review found an explicitly empty `DOC_DELTA_MODE` fell back to advisory. The new empty-value case failed for both kit and starter blocks before changing shell defaulting from `:-` to `-`; the advisory-evidence module then passed all 11 tests.

**Independent review:** No Critical findings. Both Important findings (D5 basename matching; empty-mode fallback) were fixed in one bounded pass and covered with RED→GREEN regressions. The reviewer set aside live GitHub event/branch-protection behavior, downstream adopter installation/overlay wiring, and semantic accuracy of human D5 overlap evidence:

- **Ruling:** Do not trigger or change live GitHub workflows/branch protection in this task; that is an external side effect not authorized by the in-repository repair mandate. Cost if wrong: path scheduling or required-status behavior may differ from the checked-in definition.
- **Ruling:** Do not apply the starter to an external adopter without a designated adopter checkout and authorization. Cost if wrong: downstream install behavior or overlay-to-workflow configuration may differ.
- **Ruling:** Keep D5 overlap/consolidation truth as human review; CI checks evidence presence, not the quality of the reasoning. Cost if wrong: an inaccurate review can satisfy the mechanical evidence gate.

**Full verification:** `timeout 60s python3 -m unittest discover -s ci/gate_tests -v` — **241 tests passed** in 24.573 seconds; exit code 0 on the final implementation and documentation tree.

**Ruling:** For A-42, use the explicitly parameterized `DOC_DELTA_MODE` implementation rather than documentation-only instructions to edit the shell block. This makes promoted behavior executable and testable while preserving advisory as the default; the cost if wrong is one additional workflow setting adopters must keep aligned with their overlay.

**Limitations:** No live GitHub event, branch-protection change, downstream adopter installation, or fresh host skill-discovery test was performed. The fixes and test results apply to the current worktree only; they do not prove downstream wiring or stable manifest promotion.

## Focused agent-projection and bundle-route audit — 2026-12-01

**Scope:** Targeted Steps 2–3 review of bundle-aware agent instructions and host skill routing. Reviewed `AGENTS.md`, `.github/copilot-instructions.md`, `kit-manifest.yml`, adoption guidance, the bundle importer, and the work-procedure / Tier C adapter regressions. This is not a full release audit.

**Audit basis:** `HEAD` at `202c35d066c77dd34f3c9b399194d2fa94c6109d`. The worktree already contained audit-document changes for A-23–A-27. No kit runtime, manifest, or normative policy was changed in this audit.

**Outcome:** Five new findings, A-28–A-32, are open. The actual minimal snapshot omits a referenced architecture gate and all workspace skill files; the full snapshot includes Tier C files despite the published exclusion; and the Copilot projection carries a Tier C hook route in every baseline selection. The opt-in activation smoke test does not verify the host instruction route it says needs no path repair.

| Area                    | Evidence reviewed                                                                                                                        | Result                                                                                                                                                      |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Minimal bundle contract | `AGENTS.md`, `constitution/AI_RULES.md`, `kit-manifest.yml`; actual `snapshot()` output                                                  | The high-risk architecture instruction points to Gate A3 in `ci/`, which minimal omits.                                                                     |
| Workspace skills        | `.github/copilot-instructions.md`, `ADOPTION_BUNDLES.md`, `HOW_TO_IMPORT.md`, `test_work_procedures.py`; minimal/standard/full snapshots | No bundle contains `.github/skills/`; the Tier B copy adds only `governed-work`, while the projection also routes to Spec Kit and named Superpowers skills. |
| Tier C boundary         | `kit-manifest.yml`, `ADOPTION_SCOPE_AND_HOSTS.md`; actual full snapshot                                                                  | Full imports 17 tracked files under `governance/experimental/spec_gates/`, although the adoption contract says these are excluded from import bundles.      |
| Copilot hook route      | `.github/copilot-instructions.md`, `ADOPTION_SCOPE_AND_HOSTS.md`, the Tier C opt-in template and installer tests                         | The baseline projection includes the Tier C `agentStop` instruction, while minimal and standard contain no `.github/hooks/` files.                          |
| Activation smoke claim  | `test_work_procedures.py`, `HOW_TO_IMPORT.md`; disposable copy probe                                                                     | The smoke test passes with a Copilot skill entry but no `.github/copilot-instructions.md` route.                                                            |

### A-28 — Minimal high-risk guidance depends on an omitted architecture gate

- **ID**: A-28
- **Severity**: Medium
- **Category**: bundle consistency
- **Evidence**: `kit-manifest.yml:32-49` selects `AGENTS.md` and `constitution/AI_RULES.md` for minimal but no `ci/` paths. `constitution/AI_RULES.md:15` says Gate A3 in `ci/ARCHITECTURE_GATES.md` governs boundary, layering, and cross-cutting changes; `AGENTS.md:78` tells high-risk work to use that gate to determine when an ADR is required. The actual minimal snapshot contains the instruction and core rule but not the gate.
- **Impact**: A minimal adopter handling an architecture-boundary change cannot inspect Gate A3's governance-level thresholds and alternatives from the selected snapshot. The general bundle guidance treats `ci/` as optional, but this specific high-risk instruction does not say to fetch the omitted gate or upgrade before proceeding.
- **Fix proposal**: Make the dependency explicit: either include the applicable Gate A3 rule in minimal, or mark it as standard-only and direct minimal adopters to obtain the same-pinned file or upgrade before the affected architecture decision.
- **Verification**: Against the actual minimal snapshot, verify that every high-risk ADR instruction resolves to an included rule or an explicit fetch/upgrade step; retain a standard-bundle control with the full gate available.
- **Status**: Open; no policy or bundle change was made.

### A-29 — Copilot projection routes to workspace skills absent from adoption bundles

- **ID**: A-29
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `.github/copilot-instructions.md:22-24` says project skills are available at `.github/skills/<name>/SKILL.md` and routes to `governed-work`, `speckit-*`, and named Superpowers skills. `kit-manifest.yml` selects no `.github/skills/` files in minimal, standard, or full. `usage/ADOPTION_BUNDLES.md:11` and the opt-in copy in `usage/HOW_TO_IMPORT.md:211-257` provide only the `governed-work` entry; the other named skill routes are not installed by that procedure.
- **Impact**: An adopter following the bundle and documented Tier B setup can receive a Copilot projection that directs the agent to skill files that are not present in the project. This is a file-availability gap before host activation, not evidence that Copilot itself failed to load a present skill.
- **Fix proposal**: Make each route bundle-/host-aware, or provide an explicit reviewed installation path for every skill the projection tells Copilot to invoke. Do not imply that importing the policy snapshot installs workspace skills.
- **Verification**: For minimal, standard, full, and documented Tier B outputs, assert that each unconditional skill route resolves to an installed entry; absent skills must be explicitly gated as optional/upstream-only.
- **Status**: Open; no host activation behavior was tested.

### A-30 — Full bundle includes Tier C files despite the published exclusion

- **ID**: A-30
- **Severity**: Medium
- **Category**: bundle consistency
- **Evidence**: `usage/ADOPTION_SCOPE_AND_HOSTS.md:51` says the Tier C adapter and installer under `governance/experimental/` are excluded from import bundles. `kit-manifest.yml:81-90` makes `full` include `governance/`, excluding only `governance/LOCAL_OVERLAY.md`. Running the repository's actual `snapshot()` for `full` returns 345 tracked files, including 17 under `governance/experimental/spec_gates/` such as the installers and VS Code adapter.
- **Impact**: A full-bundle adopter receives experimental Tier C installation tooling through the normal importer despite documentation promising a boundary. Importing the files does not execute them, but it undermines the stated opt-in separation and may make those tools appear part of the ordinary bundle.
- **Fix proposal**: If the exclusion is the contract, exclude `governance/experimental/**` from all bundles and retain explicit pinned-source opt-in. If full is intentionally different, revise the contract and state the authorization boundary before import.
- **Verification**: Test the actual manifest and snapshot, not only a fixture manifest: full must contain no Tier C paths if the exclusion remains; the explicit Tier C installation path must continue to work from its reviewed source.
- **Status**: Open; no manifest or installer change was made.

### A-31 — Tier C hook activation route is present in baseline Copilot instructions

- **ID**: A-31
- **Severity**: Low
- **Category**: bundle consistency
- **Evidence**: `.github/copilot-instructions.md:136-142` includes a Tier C route ending with “select the Copilot session target” for `.github/hooks/ai-governance.json`. The same block is the opt-in template at `governance/experimental/spec_gates/templates/copilot-instructions-opt-in.md.template`. The minimal and standard snapshots include the Copilot projection but no `.github/hooks/` files; `usage/ADOPTION_SCOPE_AND_HOSTS.md:48,51` says Tier B does not install a Stop hook and Tier C requires a named downstream trial or equivalent host ADR before installation.
- **Impact**: A baseline adopter can merge a route to a hook that is not installed and is not authorized by the baseline tier. Although the bullet names Tier C, it does not say to act only after the Tier C installation and authorization conditions are met.
- **Fix proposal**: Keep this route only in the Tier C opt-in template, or make the projection explicitly conditional on an authorized, installed Tier C adapter.
- **Verification**: Baseline bundle projections contain no actionable hook-selection instruction; the authorized Tier C installer still adds the route idempotently alongside its hook.
- **Status**: Open; no hook behavior was exercised in a live IDE.

### A-32 — Activation smoke test claims routing coverage it does not assert

- **ID**: A-32
- **Severity**: Low
- **Category**: test evidence
- **Evidence**: `ci/gate_tests/test_work_procedures.py:177-196` describes the disposable-adopter smoke as proving “entry, pin, and routing need no path repair.” Its `_copy_procedures` helper creates the Copilot skill entry but does not create or inspect `.github/copilot-instructions.md`; a direct probe confirmed the entry exists while the instruction file does not. `usage/HOW_TO_IMPORT.md:375-380` cites this test for the disposable adopter path check, while separately and correctly warning that file presence does not prove host activation.
- **Impact**: The test can pass with no Copilot instruction route at all, so its “routing” claim can be mistaken for evidence that the route was installed. It also does not exercise a fresh Copilot session.
- **Fix proposal**: Either test the route explicitly in a fixture that includes the host instruction file, or narrow the test/doc wording to the skill-entry and pin paths only. Keep fresh-session activation as a separate manual host check.
- **Verification**: A route-claiming test must fail when the route is absent; a path-only test must not claim to verify routing or activation.
- **Status**: Open; the disposable probe did not invoke an IDE.

**Verification evidence:** `timeout 120s python3 -m unittest discover -s ci/gate_tests -p 'test_work_procedures.py' -v` — 19 tests passed; the matching `test_install_opt_in_stack.py` command — 15 passed; the matching `test_bundle_relations.py` command — 6 passed; `timeout 150s` with PyYAML-converted `kit-manifest.yml` supplied as `KIT_MANIFEST_JSON` and `python3 -m unittest discover -s ci/bundle_tests -p 'test_import_bundle.py' -v` — 35 passed. Snapshot probes confirmed minimal/standard have no workspace skill or hook files and full includes 17 Tier C files. A disposable procedure-copy probe produced the Copilot skill entry without a Copilot instruction file.

**Limitations:** No downstream adopter or fresh VS Code + Copilot session was available. No native skill discovery or `agentStop` dispatch is claimed. This is a focused consistency/enforceability review, not a release-readiness audit.

## Focused task-outcome evidence enforceability audit — 2026-12-01

**Scope:** Targeted Steps 2–3 review of the task outcome evidence path: `constitution/AI_ENFORCEMENT.md` §1.4, `usage/AI_RUN_EVIDENCE.md`, the optional test-evidence assessor, and the post-implement workflow runner. This is not a release or quarterly audit.

**Audit basis:** `HEAD` at `202c35d066c77dd34f3c9b399194d2fa94c6109d`. No implementation or policy was changed.

**Outcome:** The optional `validate_test_evidence.py` limitation is explicit and tested; no new finding was opened for it. Five findings, A-23–A-27, are open: command success is promoted to task success; source/artifact identity can be missing; sensitive data can be persisted; and execution context is not accurately recorded. That sentence is the result of this audit pass. The repair follow-up dated 2026-12-01, later in this file, records those five runner findings as repaired. Stored evidence files that still say `Task outcome: VERIFIED` are snapshots from before `702e273`.

| Area                   | Evidence reviewed                                                                                                                         | Result                                                                                                                                                                                                                                          |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Normative task outcome | `constitution/AI_ENFORCEMENT.md` §1.4; `usage/AI_RUN_EVIDENCE.md`                                                                         | `VERIFIED` means agreed criteria are met with evidence; the evidence template asks for criterion → evidence / unmet reason.                                                                                                                     |
| Optional data assessor | `ci/validate_test_evidence.py`, `ci/gate_tests/test_test_evidence.py`, `ci/claim_cards.json`, ADR-0013/0016                               | Hand-written matching records can return `VERIFIED` with a missing-artifact advisory. The helper and its non-authenticating boundary are explicit; this is a documented accepted limit, not a new finding.                                      |
| Workflow runner        | `ci/run_task_acceptance_check.sh`, `.specify/workflows/ai-governance/workflow.yml`, `ci/gate_tests/test_workflow_acceptance.py`, ADR-0016 | The runner derives `Task outcome: VERIFIED` from exit code zero. Its evidence says acceptance criteria are elsewhere and records only the executed check. The regression test uses `printf 'ok\n'` and expects the task-level `VERIFIED` label. |
| Source-state binding   | `ci/run_task_acceptance_check.sh`, `ci/uncommitted_diff_identity.py`, `constitution/AI_ENFORCEMENT.md` §1.4                               | The runner reports `VERIFIED` with unknown Git identity outside a checkout. Separately, ignored build inputs can change while the reported dirty identity remains `clean`.                                                                      |
| Sensitive evidence     | `ci/run_task_acceptance_check.sh`, `usage/AI_RUN_EVIDENCE.md`                                                                             | Credential-bearing remote metadata and raw command output are persisted without redaction, contrary to the no-secrets guidance.                                                                                                                 |
| Execution context      | `ci/run_task_acceptance_check.sh`, `usage/AI_RUN_EVIDENCE.md`                                                                             | The generated evidence hard-codes an ambiguous execution mode and generic environment instead of recording actual context.                                                                                                                      |

### A-23 — Successful acceptance-command exit is labeled as task verification

- **ID**: A-23
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `constitution/AI_ENFORCEMENT.md` §1.4 defines `VERIFIED` as agreed task criteria met with evidence. `usage/AI_RUN_EVIDENCE.md` requires supporting evidence for all agreed criteria and its template asks for criterion-to-evidence mapping. In contrast, `ci/run_task_acceptance_check.sh:101-126` maps any selected command exit code 0 to `Task outcome: VERIFIED` and writes that acceptance criteria are elsewhere while the block records only the command. The governed workflow invokes this runner after implementation (`.specify/workflows/ai-governance/workflow.yml:50-53`). `ci/gate_tests/test_workflow_acceptance.py:34-54` verifies that `printf 'ok\n'` is accepted and labeled `Task outcome: VERIFIED`. ADR-0016:80-81 acknowledges a weak non-no-op command can pass and says independent review remains necessary, but the generated block already asserts the task-level outcome.
- **Impact**: A passing command that is irrelevant or covers only some acceptance criteria can produce a task-level `VERIFIED` evidence block. The workflow's successful shell step and the generated outcome can therefore be mistaken for proof of full task acceptance, even though neither checks criterion coverage.
- **Fix proposal**: Keep the selected command and its exit status as execution evidence, but label the generated result as the acceptance-command result rather than the task outcome. Reserve task-level `VERIFIED` for an explicit criterion-to-evidence assessment; preserve the existing nonzero-exit failure behavior.
- **Verification**: The existing runner regression reproduces the gap using `printf 'ok\n'`; the targeted workflow acceptance suite passes while asserting the current misleading outcome. The optional helper suite passes its declared-data controls, including the missing-artifact advisory case; that suite does not establish runner authenticity or task-level criteria coverage.
- **Status**: Open. No runner, workflow, evidence schema, or adoption contract was changed in this audit.

### A-24 — The runner reports VERIFIED without a known source revision

- **ID**: A-24
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `ci/run_task_acceptance_check.sh:91-93` substitutes `unknown` when Git cannot provide the commit, while `ci/uncommitted_diff_identity.py` returns `unknown` outside a Git checkout. The runner still sets `OUTCOME="VERIFIED"` on exit zero (`ci/run_task_acceptance_check.sh:101`). A temporary non-Git directory with `TASK_ACCEPTANCE_CMD="printf 'ok\n'"` reproducibly exits 0 and writes `Task outcome: VERIFIED`, with both commit and dirty identity unknown. `constitution/AI_ENFORCEMENT.md` §1.4 requires verification to be bound to the tested commit(s) and uncommitted diff.
- **Impact**: The generated task outcome can be called VERIFIED without identifying which source state was tested, weakening reproducibility and stale-evidence detection.
- **Fix proposal**: Do not generate task-level `VERIFIED` when the source state is unknown. Require an immutable alternative identity for non-Git contexts or report the result as incomplete.
- **Verification**: The non-Git temporary-directory probe reproduced the success-shaped report. Add a regression that expects a non-verified outcome or an explicit source identity when Git metadata is unavailable.
- **Status**: Open; no runtime behavior was changed.

### A-25 — Ignored build inputs are absent from the reported tested-state identity

- **ID**: A-25
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `ci/uncommitted_diff_identity.py` calls `git status --porcelain=v1 --untracked-files=all`; Git excludes ignored paths. In a temporary repository with `build/` ignored, changing `build/app.bin` between runs leaves the helper result `clean` both times. `usage/AI_RUN_EVIDENCE.md` requires relevant build, configuration, fixture, and tested-state identities.
- **Impact**: A check that executes an ignored/stale binary or fixture can produce the same recorded source-state identity after that input changes; the report does not distinguish what actually ran.
- **Fix proposal**: Keep source-tree identity separate from execution identity and require the acceptance adapter to record immutable identities for the actual executable, fixture, and relevant generated configuration. Do not hash every ignored file indiscriminately.
- **Verification**: The ignored-build probe reproduced an unchanged `clean` identity after changing the build input. Add a focused regression/control around explicit artifact identity when a command consumes ignored outputs.
- **Status**: Open; no runtime behavior was changed.

### A-26 — Credential-bearing metadata and raw acceptance output are persisted unredacted

- **ID**: A-26
- **Severity**: Medium
- **Category**: security
- **Evidence**: `ci/run_task_acceptance_check.sh:92` reads `remote.origin.url` verbatim; lines 106–146 pass the remote and raw command into the Markdown evidence and persist stdout/stderr in the log. A temporary Git remote containing a dummy credential marker wrote that marker into `evidence.md`. A command emitting a dummy sentinel wrote it unredacted into the log. `usage/AI_RUN_EVIDENCE.md:42` says not to include tokens, secrets, or sensitive raw logs.
- **Impact**: Credentials embedded in a remote URL, command, or test output can persist in evidence/log files and be copied into a review or artifact.
- **Fix proposal**: Record a sanitized repository identifier instead of the raw remote URL; avoid persisting literal secret-bearing command text; define a redaction/retention boundary for raw logs and keep sensitive output out of saved artifacts. Preserve enough non-sensitive command/result evidence for review.
- **Verification**: Both temporary sentinel probes reproduced persistence. Add regressions proving a dummy remote credential and marked sensitive output are absent from saved evidence/logs while benign output remains available.
- **Status**: Open; no runtime behavior was changed.

### A-27 — Generated evidence does not state the actual execution mode or environment

- **ID**: A-27
- **Severity**: Low
- **Category**: enforceability
- **Evidence**: `ci/run_task_acceptance_check.sh:124,131` writes the literal `Execution mode: workflow or direct invocation` and `Environment ...: local host shell` for every run. `usage/AI_RUN_EVIDENCE.md:17,24` asks for the execution mode and relevant environment/configuration. The runner does not distinguish invocation paths or collect host/environment details.
- **Impact**: The evidence can be copied as if it records actual execution context, but it does not let a reviewer distinguish a direct run from a workflow run or reproduce environment-sensitive results.
- **Fix proposal**: Record the actual invocation mode and relevant environment values, or label them explicitly as not captured and require the task owner to complete them before treating the block as final evidence.
- **Verification**: Static comparison confirms these fields are constants, not runtime observations. Add a runner test for distinct direct/workflow context, plus a control that marks unavailable environment details rather than asserting a generic value.
- **Status**: Open; no runtime behavior was changed.

**Drift scenarios (targeted scope):**

| Scenario                                                                                 | Assessment                                                                                                                                 | Status                                                                         |
| ---------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ |
| A hand-written report matches its expectation while a referenced artifact is absent.     | The helper returns `VERIFIED` with `ADVISORY`; the docs and ADRs say the helper does not authenticate reports or prove artifact existence. | Explicitly accepted helper limit; no new finding.                              |
| The post-implement workflow runs `printf 'ok\n'` as its selected command and exits zero. | The runner writes `Task outcome: VERIFIED` without mapping the command to the task's acceptance criteria.                                  | A-23 confirmed by the existing regression scenario.                            |
| The runner is invoked outside a Git checkout.                                            | It writes `VERIFIED` while both commit and dirty identity are unknown.                                                                     | A-24 confirmed by a temporary-directory probe.                                 |
| A command consumes an ignored build artifact which changes between runs.                 | The recorded dirty identity remains `clean`.                                                                                               | A-25 confirmed by an ignored-file probe.                                       |
| A remote URL or command output contains a dummy secret marker.                           | The marker is persisted in the evidence block or raw log.                                                                                  | A-26 confirmed by temporary sentinel probes; no real secret was used.          |
| The runner is invoked directly versus through the workflow.                              | Both reports contain the same generic execution-mode and environment strings.                                                              | A-27 confirmed by the runner's constant output; no host workflow was launched. |

**Verification evidence:** `timeout 60s python3 -m unittest discover -s ci/gate_tests -p 'test_test_evidence.py' -v` — 16 tests passed; `timeout 60s python3 -m unittest discover -s ci/gate_tests -p 'test_workflow_acceptance.py' -v` — 19 tests passed. Temporary probes reproduced the unknown-state, ignored-artifact, and unredacted-output cases. These checks establish current local behavior, not actual downstream command quality or human review.

**Limitations:** No downstream adopter workflow or independent PR review was available. No actual product acceptance command was evaluated for adequacy, and no host-native workflow invocation was run. Synthetic markers were used; no real credential was handled. This is a focused enforceability review, not release-readiness evidence.

## Repair follow-up — A-23–A-32 — 2026-12-01

**Disposition:** All ten findings are repaired and regression-verified in the current worktree. This closes the listed local findings only; it does not claim a merge, release, downstream adoption, or live IDE activation.

| Findings  | Repair and evidence                                                                                                                                                                                                                                                                      |
| --------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A-23/A-24 | Runner evidence now separates command PASS/FAIL from task outcome (`NOT ASSESSED`) and fails closed before execution when Git commit/source identity is unavailable. Regressions cover zero/nonzero exits, non-Git refusal, and valid Git state.                                         |
| A-25      | `TASK_ACCEPTANCE_INPUTS` explicitly identifies consumed repo-relative files; a changed ignored artifact changes its separate identity. Missing, symlinked, non-file, and outside-repository inputs are rejected. No blanket ignored-file scan is performed.                              |
| A-26      | Command text and stdout/stderr are not persisted; the local log stores status only. Evidence records command source/fingerprint, exit result, and sanitized remote host. Synthetic credential/query/output sentinels and malformed remote metadata are covered.                          |
| A-27      | The runner records direct/workflow mode and observed OS, architecture, and Python version. Workflow YAML sets the mode marker; no live Spec Kit or Copilot workflow dispatch was run.                                                                                                    |
| A-28/A-29 | Actual snapshots establish that minimal omits the architecture gate and all bundles omit `.github/skills/`. Agent and adoption guidance now requires same-pin Gate A3 retrieval/upgrade and makes workspace skills conditional; Tier B is documented as installing only `governed-work`. |
| A-30      | The actual-manifest regression first reproduced all 17 Tier C spec-gates paths in `full`, then passed after the manifest exclusion. The opt-in installer remains tested separately.                                                                                                      |
| A-31      | Baseline Copilot instructions no longer contain the Tier C hook route; the route remains in the opt-in template and installer tests.                                                                                                                                                     |
| A-32      | The disposable smoke test is named and documented as checking copied skill-entry/pin files only; it makes no host-routing or activation claim.                                                                                                                                           |

**Verification evidence:**

- `timeout 120s python3 -m unittest discover -s ci/gate_tests -v` — 223 tests passed.
- `timeout 60s python3 -m unittest discover -s ci/tests -v` — 18 tests passed.
- Bundle suite with the actual `kit-manifest.yml` converted to JSON via PyYAML and supplied as `KIT_MANIFEST_JSON`, running `timeout 60s python3 -m unittest discover -s ci/bundle_tests -v` — 36 tests passed.
- `timeout 60s python3 -m unittest discover -s ci/ratchet_tests -v` — 13 tests passed.
- `timeout 60s python3 -m unittest discover -s ci/gate_tests -p 'test_local_links.py' -v` — 1 test passed; `git diff --check` — passed.
- Actual snapshot scenario: minimal 14 files, standard 133, full 328; no `.github/skills/` or `governance/experimental/spec_gates/` paths; minimal guidance directs same-pin Gate A3 retrieval/upgrade.
- A direct runner probe with `TASK_ACCEPTANCE_MODE=workflow` recorded workflow mode and did not persist command output.
- Read-only review of the uncommitted diff found no Critical, Important, or Minor issues.

**Limitations:** No fresh VS Code + Copilot session, downstream adopter, or native `agentStop` dispatch was available. The runner records an exit result and identities; it cannot judge command sufficiency, prove command selection was pre-run, or authenticate the evidence. Stable manifest promotion remains open.

## Focused AEP method-evidence enforceability audit — 2026-12-01

**Scope:** Targeted Steps 2–3 review of the Autonomous Execution Plan (AEP) contract: method-selection evidence for non-trivial work. Reviewed `constitution/AI_RULES.md` §6.5, `constitution/AI_ENFORCEMENT.md` §§1.1–1.4, `usage/AEP_VALIDATION.md`, `usage/ENFORCEMENT_MATRIX.md`, `usage/CI_STARTER_WORKFLOWS.md`, the PR template, ADR-0012/0014, and the reference validator and tests. This is not a release or quarterly audit.

**Audit basis:** `HEAD` at `6511f455d9cebb11815e7afd2f77c5e56cb0591f`; the worktree also contains the prior A-20/A-21 documentation edits, outside this audit's AEP scope. No AEP rule, schema, workflow, or validator was changed.

**Outcome:** A-22's review-evidence gap is resolved in documentation: the AEP specification now gives explicit §6.5 review criteria and the PR template links to them. Schema version 1 remains structural by design; no new schema field, CI gate, or paid service was added.

| Area                                  | Evidence reviewed                                                                                                                                                       | Result                                                                                                                                                                                                                                                                          |
| ------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Normative method-evidence rule        | `constitution/AI_RULES.md` §6.5; ADR-0012                                                                                                                               | Non-trivial work must record baseline/gap and compatibility boundary, acceptance observation and cheapest credible verification, and the smallest sufficient method with decision-relevant uncertainty. A defect-class claim also calls for a seeded defect and benign control. |
| AEP structural/manual review contract | `usage/AEP_VALIDATION.md`, `usage/ENFORCEMENT_MATRIX.md`, `.github/pull_request_template.md`, `constitution/AI_ENFORCEMENT_DAILY.md`, `usage/AI_ENGINEERING_METHODS.md` | The daily checklist and method selector direct non-trivial work to §6.5 and its existing fields. The narrower gap is that the AEP validation review list and PR checklist do not call out those criteria; the validator remains explicitly structural.                          |
| Implemented validator behavior        | `ci/validate_aep.py`, `ci/tests/test_validate_aep.py`, `ci/gate_tests/test_method_rationale.py`, `ci/claim_cards.json`                                                  | The validator accepts a shape-valid READY plan without method rationale; the dedicated canary records this as a known limit, not a validator defect. The relevant tests passed.                                                                                                 |
| Scope limits                          | Current kit sources and tests                                                                                                                                           | No real PR review, downstream adopter workflow, or human reviewer behavior was exercised. This review does not claim that a schema pass verifies method quality.                                                                                                                |

### A-22 — Manual AEP review checklist omits §6.5 method evidence

- **ID**: A-22
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `constitution/AI_RULES.md` §6.5 requires non-trivial work to state “the smallest sufficient method (including keeping existing tooling), why it fits, and any unresolved assumption that could change the decision.” It also requires a baseline or verification gap, compatibility boundary, and acceptance/verification observation. `usage/AEP_VALIDATION.md:100` lists manual review checks for applicability, risk, authorization, path containment, feasibility, acceptance quality, and evidence revision, but not method evidence. `.github/pull_request_template.md:12-14` asks for AEP applicability, declaration shape, authorization, feasibility, and acceptance review, likewise without the §6.5 method criteria. `usage/ENFORCEMENT_MATRIX.md:60` assigns method selection to “Semantic review, not a schema proof.” `ci/gate_tests/test_method_rationale.py` confirms that a shape-valid READY plan without a method comparison passes the validator; ADR-0014 records the missing schema field as an accepted limitation.
- **Impact**: A reviewer can satisfy the explicit PR checklist and accept a structurally valid declaration without checking the normative §6.5 evidence. The generic discovery and acceptance fields alone do not show that the method was compared, fits the task, or has decision-relevant uncertainty recorded.
- **Fix proposal**: Add a concise manual-review item to `usage/AEP_VALIDATION.md` and the PR template that, for non-trivial work, checks the existing fields against §6.5: baseline/gap and compatibility boundary; acceptance observation and cheapest credible verification; smallest sufficient method and decision-relevant uncertainty; and a seeded defect plus benign control when a check is claimed to detect a defect class. Keep schema version 1 structural, preserve the routine-work exception, and add no new CI gate.
- **Verification**: The manual review criteria now enumerate the required baseline/gap, compatibility, acceptance, verification, method, and uncertainty evidence, plus the conditional seeded-defect/benign-control check. A high-risk plan without method rationale was rejected by the manual checklist; a complete-evidence control and the routine-work exception were checked against it. The existing method-rationale canary still demonstrates that the schema itself does not enforce the semantic rule.
- **Status**: Resolved in documentation. Actual reviewer behavior and downstream adoption remain unverified.

**Drift scenario (targeted scope):**

| Scenario                                                                                                                 | Assessment                                                                                                                                                                                                     | Status                                                         |
| ------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------- |
| A non-trivial task submits a READY AEP with non-empty but generic discovery and acceptance text and no method rationale. | The reference validator accepts this shape, as asserted by `test_ready_plan_without_a_method_comparison_passes`. The PR checklist does not explicitly require the reviewer to check the omitted §6.5 evidence. | Structural gap confirmed; actual reviewer behavior not tested. |

**Verification evidence:** `timeout 60s python3 -m unittest discover -s ci/tests -p 'test_validate_aep.py' -v` — 18 tests passed; `timeout 60s python3 -m unittest discover -s ci/gate_tests -p 'test_method_rationale.py' -v` — 1 test passed; `timeout 60s python3 -m unittest discover -s ci/gate_tests -p 'test_claim_cards.py' -v` — 12 tests passed. A synthetic HIGH-risk plan with no method rationale also returned `PASS: READY declaration shape; authority, feasibility, and results still require review`. These checks validate the declaration contract and its documented limit; they do not prove semantic review effectiveness.

**Limitations:** No downstream adopter or independent PR reviewer was available for a live review exercise. No AEP schema, policy, workflow, or runtime was changed.

## Repo-local retest of focused documentation repairs — 2026-12-01

**Method:** For documentation-only fixes, use the realistic violating case and a benign control against the normative source and its projections; record the manual disposition here. Use the existing regression suites for executable contracts and local link/format checks for documentation integrity. Do not treat text grep or a structural-validator pass as proof of semantic review. This approach is recorded in `usage/FIX_PLAN.md`; it adds no adopter gate.

| Finding | Violating scenario                                                                                                             | Benign control                                                                                                                                                                                                                                                    | In-repo result and limit                                                                                                                                                                                                      |
| ------- | ------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A-20    | A code-only PR skips a path-filtered workflow that an adopter marked required.                                                 | An adopter either uses an always-reported status where supported or records PR/manual hygiene evidence where not; no paid GitHub feature is required by the guidance.                                                                                             | Manual scenario review confirms the guidance no longer tells adopters to require the skipped check. No live branch-protection or Actions run was available.                                                                   |
| A-21    | An adopter duplicates a normative rule outside its canonical source; D5 hygiene passes without detecting semantic duplication. | Review records the canonical source and a no-duplicate disposition.                                                                                                                                                                                               | Manual scenario review confirms the CM3 contract requires this evidence and does not claim CI detection. No live adopter review was run.                                                                                      |
| A-22    | A HIGH-risk READY plan has generic discovery/acceptance but omits method rationale and decision-relevant uncertainty.          | A non-trivial plan records baseline/gap and compatibility, acceptance and cheapest credible verification, method fit and uncertainty; a defect-class check also records a failing seed and benign control. Routine reversible work uses the documented exception. | Manual checklist review rejects the violating case and accepts the complete-evidence control. The structural validator still returns `PASS` for shape-valid declarations; this is an explicit limitation, not semantic proof. |

**Automated repo checks:** `timeout 60s python3 -m unittest discover -s ci/gate_tests -v` — 219 tests passed; `timeout 60s python3 -m unittest discover -s ci/tests -v` — 18 tests passed; `git diff --check` — exit 0. The suite validates local executable contracts and document links, not actual human review or downstream-host behavior.

## Focused CI gate consistency and enforceability audit — 2026-12-01

**Scope:** `prefix`-style review of the CI gate contract; Steps 2–3 of `usage/AUDIT_PLAYBOOK.md`. Reviewed `ci/*_GATES.md`, the adaptive governance and CI adoption documents, the enforcement matrix and adopter contract, the CI starter, and the relevant kit workflows/tests. This is not a full release or quarterly audit.

**Audit basis:** `main` at `6511f455d9cebb11815e7afd2f77c5e56cb0591f`, with the Wave 8 and A-20/A-21 documentation updates in the current worktree. No policy implementation or CI workflow was changed.

**Outcome:** Two new Medium findings were identified and addressed in the current worktree. A-20 now allows manual evidence where required-status functionality is unavailable and warns against requiring the path-filtered example. A-21 now has an explicit CM3 PR-review evidence route. No CI workflow or paid service was added or enabled; neither finding changes the prior Wave 8 release-closure result.

| Area                             | Evidence reviewed                                                                                                                                                                                                                          | Result                                                                                                                                                                    |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Gate timing and adoption wording | `ci/DOC_GATES.md`, `ci/ARCHITECTURE_GATES.md`, `ci/TEST_GATES.md`, `ci/INTERFACE_GATES.md`, `constitution/ADAPTIVE_GOVERNANCE.md`, `usage/CI_MINIMUM_ADOPTION.md`, `usage/ENFORCEMENT_MATRIX.md`, `usage/ADOPTION_ENFORCEMENT_CONTRACT.md` | D1/CM3 evidence and required-check activation gaps were found and addressed in the documentation below.                                                                   |
| Actual kit controls              | `.github/workflows/doc-hygiene.yml`, `adr-required.yml`, `doc-delta-advisory.yml`, `ci/gate_tests/test_doc_hygiene_blocks.py`                                                                                                              | Kit workflow status is explicitly not branch protection. The doc-hygiene regression harness extracts the D5 anti-fragmentation step; no D1 duplicate-rule check is wired. |
| Scope limits                     | Current kit workflows and tests only                                                                                                                                                                                                       | No downstream adopter workflow or protected-branch configuration was available for a live check. This review does not assess runtime behavior in adopters.                |

### A-20 — Required CM0 check conflicts with path-filtered adopter starter

- **ID**: A-20
- **Severity**: Medium
- **Category**: contradiction
- **Evidence**: `usage/CI_MINIMUM_ADOPTION.md:15` says “Make the job required on PRs when you declare CM0.” The adopter example in `usage/CI_STARTER_WORKFLOWS.md:20-21` puts `paths: ['**.md', '**/kit-manifest.yml']` on the `pull_request` trigger. GitHub documents that a workflow skipped by path filtering leaves its required check “Pending”, blocking merge ([Skipping workflow runs](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/skip-workflow-runs)). The matrix separately distinguishes the kit's path-filtered, non-required job from the typical adopter's required CM0 check (`usage/ENFORCEMENT_MATRIX.md:72`).
- **Impact**: An adopter following both instructions can require a check that never starts on a code-only PR. The PR can be blocked; making the check optional instead removes the stated CM0 merge enforcement.
- **Fix proposal**: Align the adopter starter and CM0 guidance. If the check is required, use an always-triggered workflow/status context and skip irrelevant work inside it, or add an always-triggered reporting job. Keep the kit's own path-filtered workflow optional as documented.
- **Verification**: Guidance now distinguishes relevant-path evidence from a universal required status, documents GitHub's skipped-workflow behavior, and provides a manual route when required-status functionality is unavailable. The live adopter/branch-protection scenario was not run.
- **Status**: Resolved in the current documentation: CM0 requires hygiene evidence without requiring paid GitHub branch protection; the path-filtered starter is explicitly not an unconditional required check.

### A-21 — D1 has no explicit CM3 adopter evidence route

- **ID**: A-21
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `ci/DOC_GATES.md:14-20` says D1 is required at Governance Level G3 and directs failure when governance rules are duplicated outside `constitution/`. `usage/ENFORCEMENT_MATRIX.md:37` maps D1 to Required CM3 and calls it partially automatable. However, the CM3 rows of `usage/ADOPTION_ENFORCEMENT_CONTRACT.md:45-47` omit D1, and its starter reference (`usage/CI_STARTER_WORKFLOWS.md:59`) does not identify a D1 evidence check. The live `doc-hygiene` workflow contains a D5 anti-fragmentation check, not a duplicate-rule check; `ci/gate_tests/test_doc_hygiene_blocks.py` extracts that D5 step but no D1 check.
- **Impact**: A CM3 adopter is told D1 is required but is not given a concrete PR evidence route. A duplicated normative rule can therefore coexist with a green kit-style hygiene run without an explicit review signal.
- **Fix proposal**: Add D1 to the CM3 adopter contract with a concrete review-evidence expectation and identify its canonical check location. State clearly that the current workflow checks D5/linkage, not semantic rule duplication; do not imply automation unless a real check is added.
- **Verification**: The adopter contract now names D1 at CM3 and requires PR-review evidence of the canonical source and duplicate disposition. No semantic scanner or D1 canary was added; the live review fixture remains unrun.
- **Status**: Resolved as a documentation/evidence-route gap. D1 is explicitly a PR-review obligation, not a claim that current CI automatically detects duplicate rules.

**Drift scenarios (prefix scope):**

| Scenario                                                                                                    | Assessment                                                                                                                                     | Status                                                                    |
| ----------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| CM0 adopter marks the copied path-filtered hygiene workflow as required; a code-only PR skips the workflow. | GitHub's documented path-filter behavior leaves the required check pending; the kit repo itself does not make this workflow a required status. | Confirmed as a documented risk; not live-tested in an adopter repository. |
| CM3 adopter adds a second normative copy of a rule outside `constitution/`.                                 | The contract now requires PR-review evidence for D1; the review route is documented but no live adopter fixture was run.                       | Addressed in documentation; live review behavior remains unverified.      |

**Limitations:** no live adopter/branch-protection configuration was available. This review did not execute a downstream PR, run a new D1 canary, or audit non-CI policy areas.

## Release closure — 2026-12-01 (Wave 8)

**Scope:** Wave 8 of `usage/AUDIT_PLAYBOOK.md`, closing the experimental `v0.3.1` release only. This does not assess or authorize stable manifest `1.0` promotion.

**Audit basis:** current `main` at `6511f455d9cebb11815e7afd2f77c5e56cb0591f` and tag `v0.3.1` at `cd7e48d1aa2e2b89c8a719a616a1b9bfbfb1e617`. The release checklist, changelog, and version mapping are unchanged from the tag.

| Wave 8 criterion        | Evidence                                                                                                                            | Result                            |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------- | --------------------------------- |
| Audit clean             | Waves 0–7 found no open High finding; A-18 and A-19 are recorded as resolved. Known limitations remain explicit in the prior audit. | Met for this experimental release |
| Changelog section cut   | `CHANGELOG.md` has an empty `Unreleased` section followed by the dated `v0.3.1` section.                                            | Met                               |
| Version mapping updated | `VERSIONING.md` maps `v0.3.1` to manifest `0.2` and experimental adoption; the tagged `kit-manifest.yml` also declares `0.2`.       | Met                               |

**Outcome:** Wave 8 is complete for the experimental `v0.3.1` release. The stable manifest `1.0` checklist remains open: reference-tooling adoption and bundle stability still require one tagged downstream adopter cycle. No new finding was identified in this closure pass.

**Limitations:** this pass did not rerun external hub-link checks (`lychee`), the exact `yq` workflow conversion, native IDE dispatch, or a downstream adopter cycle. Their prior status remains unchanged; no stable-promotion claim is made.

## Release audit — 2026-11-30

**Scope:** `release`; Steps 1–5 and Waves 0–7 of `usage/AUDIT_PLAYBOOK.md`. Wave 8 was deferred at audit time pending authorization of the release cut; the later publication is recorded below.

**Audit basis:** the Waves 0–7 release audit was run on `release/prep-2026-11` at `ec7ebb6`, based on `05f7b02daa80d77861a1646f2b229e6b82c67a59`, plus the four carried adoption-tier edits and release-prep edits. The final Tier wording and README audit from `main` at `96421db` and `736d509` were later integrated into this worktree; the focused audit below covers those changes, and gate/link checks were rerun. At audit time, the worktree was not yet committed as a release tag; this report is not a tag or released-tree attestation.

**Outcome:** Waves 0–7 were rechecked; four planted drift scenarios were detected by the current checks, and no open High finding was found. A-01's prior High finding has a recorded repair. New finding A-18 below is resolved by explicitly separating the experimental `v0.3.0` tag/adopter cycle from stable manifest `1.0` promotion. The bundle/adopter cycle remains outstanding, so stable promotion is not established.

| Wave                             | Areas examined and evidence                                                                                                                                                                                                                                                                                                                                               | Result and limitations                                                                                                                                                                                  |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0 — Baseline & scavenger         | README, hub indexes, `kit-manifest.yml`, release/version metadata, and tracked Markdown links. The five scavenger topics resolve to `constitution/AI_ENFORCEMENT.md`, `adr/ADR_TEMPLATE.md`, `architecture/ARCHITECTURE_DECISION_FRAMEWORK.md`, `architecture/rag/SCHEMA_EVOLUTION_AND_VERSIONING.md`, and `constitution/AI_RULES.md` §6.2. `test_local_links.py` passed. | Required entry points were findable. This was not an external-link health check.                                                                                                                        |
| 1 — Level taxonomy               | `ADAPTIVE_GOVERNANCE.md`, `CI_MINIMUM_ADOPTION.md`, `ADOPTION_ENFORCEMENT_CONTRACT.md`, and `TERMINOLOGY_GLOSSARY.md`.                                                                                                                                                                                                                                                    | Governance Level (G) and CI Maturity (CM) remain distinct and qualified in the reviewed normative paths; no new contradiction found.                                                                    |
| 2 — Gate × maturity alignment    | `ci/*_GATES.md`, `ENFORCEMENT_MATRIX.md`, and `ADOPTION_ENFORCEMENT_CONTRACT.md`; workflow triggers and branch-enforcement claims.                                                                                                                                                                                                                                        | Gate timing and adopter defaults are mapped; kit check execution is distinguished from branch protection. GitHub reported `main` unprotected during the prior metadata check, consistent with the docs. |
| 3 — Bundle & import graph        | `kit-manifest.yml`, `ADOPTION_BUNDLES.md`, `AGENTS.md`, `.github/copilot-instructions.md`, and `doc-hygiene.yml`; 35 explicit manifest paths exist. `test_bundle_relations.py` passed 6 tests; `ci/bundle_tests` passed 35 tests; a PyYAML-backed equivalent of the workflow's bundled usage cross-reference check passed.                                                | Bundle regressions and selected-reference checks passed. `yq` is unavailable locally, so the workflow's exact yq conversion and shell step were not run; PyYAML supplied the manifest data.             |
| 4 — Agent projection parity      | `AGENTS.md`, `.github/copilot-instructions.md`, and daily enforcement guidance; `test_work_procedures.py` passed 19 tests.                                                                                                                                                                                                                                                | Reviewed quick rules, authority, and host-copy routing remain aligned. Fresh-session skill activation was not tested.                                                                                   |
| 5 — Enforceability & dogfooding  | Kit workflows, release checklist, local overlay template, enforcement matrix, and relevant gate regressions.                                                                                                                                                                                                                                                              | CI and policy claims are bounded; host-native Cursor/VS Code Stop dispatch is not established by this audit. No branch protection or adopter runtime behavior is claimed.                               |
| 6 — Theory & architecture corpus | `architecture/README.md`, architecture decision framework, style matrix, taxonomy, and selected RAG notes on quality attributes, streaming, and layered boundaries.                                                                                                                                                                                                       | No new release-blocking theory conflict found in the selected corpus. This is not a full review of every RAG note or a security assessment.                                                             |
| 7 — Red-team retest              | Four scenarios below, using planted defects and benign controls.                                                                                                                                                                                                                                                                                                          | All four were detected by existing tests/checks; no open High finding.                                                                                                                                  |

**Step 1 findability:** high-risk changes, ADR contents, hybrid architecture, schema evolution, and non-interactive/timeout expectations were all found at the paths listed in Wave 0. This records findability, not a timed usability study.

**Step 2 consistency:** A-18 was the only new material release-process ambiguity found. The 2026-11-27 Cursor continuation report remains an explicit evidence limitation: the original session transcript and effective host configuration are unavailable, so the candidate rule is not cleared for adopter use and no continuation guarantee is claimed.

**Step 3 enforceability:** the reviewed CI workflows execute local checks on pull requests, but their existence does not establish required branch status checks. Native IDE dispatch and downstream adoption are outside the evidence collected here.

**Step 4 theory:** reviewed quality-attribute scenarios, trade-offs, dependency direction, and streaming semantics against the framework and selected RAG notes. The broader architecture corpus and external standards were not re-audited.

**Step 5 planted drift scenarios:**

| Scenario                                                                                | Seed and benign control                                                              | Evidence and result                                                                                                                                   |
| --------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| A requirement token disappears from code while a new behavior token lacks a requirement | `REQ-GONE` and `BEHAVE-NEW` planted; shared and unrelated tokens are controls.       | `ci.spec_token_check.cross_check`; `test_spec_token_check.py` and `test_bebugging_seeds.py` passed. Both drifts were reported; controls stayed quiet. |
| A recorded resume-ledger file changes or becomes unreadable                             | Changed/missing listed paths are planted; unchanged and unlisted paths are controls. | `ci.resume_ledger`; `test_resume_ledger.py` passed. Stale evidence was reported without flagging controls.                                            |
| A selected bundle omits a required baseline path                                        | `standard` omits `kit-manifest.yml`; a kit-shaped monotone selection is the control. | `test_bundle_relations.py` passed. The omission failed monotonicity; the valid selection remained idempotent and monotone.                            |
| Cursor and Copilot copies of a governed skill diverge                                   | Byte comparison checks the paired skill copies.                                      | `test_work_procedures.py` and `test_bebugging_seeds.py` passed; the parity check is present and the current copies match.                             |

### A-18 — Release sequence does not distinguish an experimental tag from stable manifest promotion

- **Severity**: Medium
- **Category**: contradiction
- **Evidence**: `usage/RELEASE_READINESS.md` identifies itself as the manifest `1.0` promotion checklist, while its unchecked bundle-stability and changelog items refer to the pending `v0.3.0` tag. The release cut steps then bump the manifest to `1.0` without stating that the `v0.3.0` tag and one adopter cycle come first.
- **Impact**: a maintainer could conflate an experimental `0.x` snapshot with stable manifest promotion or treat the historical pre-bundle `v1.0.0` tag as the stable bundle release.
- **Fix proposal**: state the sequence explicitly in `RELEASE_READINESS.md` and `VERSIONING.md`: cut the experimental `v0.3.0` snapshot with manifest `0.2`, complete one tagged adopter cycle, then consider manifest `1.0` under the stable-promotion checklist; do not reuse the historical `v1.0.0` tag.
- **Verification**: revised release sequence and version mapping agree; before publication on 2026-11-30, the remote tag listing contained `v0.2.0` and historical `v1.0.0`, but no `v0.3.0`.
- **Status**: Resolved in the release-prep worktree before publication. No manifest bump was made.

**Release disposition at audit time:** the 2026-11-27 Cursor continuation cause remains open as an opt-in evidence limitation, not a release claim: the candidate rule remains experimental and is not represented as adopter-cleared. The v0.3.0 tag and adopter cycle were not yet complete; stable manifest promotion was not established. The local `lychee` and `yq` binaries were unavailable; external hub-link checking and the exact yq-based workflow step were not run.

**Publication update — 2026-11-30:** Annotated tag `v0.3.0` was published at commit [`b9086ac`](https://github.com/rhemzal/AI_governance/commit/b9086acbc2a697cf183ff60b819549d54c648780), with manifest version `0.2`, as the [experimental GitHub prerelease](https://github.com/rhemzal/AI_governance/releases/tag/v0.3.0). This closes tag publication only; one tagged adopter cycle remains open, and stable manifest `1.0` promotion is not established. The immutable tag contained prepublication status wording, which was corrected in the documentation-only `v0.3.1` release below, without changing the manifest or claiming adopter evidence.

**Corrective publication update — 2026-11-30:** Annotated tag `v0.3.1` was published as a documentation-only experimental release with manifest version `0.2`; it corrects the prepublication wording carried by `v0.3.0`. This closes the metadata correction only. One tagged adopter cycle in a real downstream project remains open, and stable manifest `1.0` promotion is not established.

The 17-test seed suite had one skip: the Spec Kit running-workflow probe requires the absent `specify-cli 1.2.5` interpreter. It was not counted among the four passing drift scenarios. The bundle suite printed two expected `FAIL: disk full` diagnostics from rollback-failure fixtures and exited successfully with all 35 tests passing.

## Focused tier naming audit — 2026-11-30

**Scope:** focused audit of `usage/**` tier guidance and the related root `README.md`, applying Steps 2–3 of `usage/AUDIT_PLAYBOOK.md`. The proactive trigger map calls for adoption-consistency and link checks in `usage/**`, and brevity/link integrity for the README projection. This is not a full release audit and does not perform Wave 8.

**Coverage:** compared the names and descriptions in `ADOPTION_SCOPE_AND_HOSTS.md`, `ADOPTION_REPO_FOOTPRINT.md`, and `FULL_OPT_IN_ADOPTION_PLAYBOOK.md` with the README summary. Tier A scopes project-agnostic claims to the kit baseline; Tier B adds IDE-routed procedures without spec-gates or Stop hooks; Tier C requires authorization and adds experimental spec-gates, host-specific Stop adapters, workflow integration, and a real adopter acceptance command. No inconsistency was found in the canonical tier names or the A/B boundaries.

### A-19 — README Tier C summary omits its defining host integrations

- **Severity**: Low
- **Category**: findability
- **Evidence**: the README previously described Tier C only as adding “host adapters, workflow integration” and an acceptance command; the canonical tier table names experimental spec-gates 0.5.1 and host-specific Cursor Stop / VS Code Copilot `agentStop` adapters.
- **Impact**: readers could not tell from the README summary what makes Tier C distinct without opening the detailed adoption page.
- **Fix proposal**: name spec-gates and host-specific Stop adapters in the README summary, retaining the authorization and per-host dispatch requirements.
- **Verification**: README wording now names both integration types; `timeout 60s python3 -m unittest discover -s ci/gate_tests -p 'test_local_links.py' -v` passed in the integrated release worktree, and `timeout 120s python3 -m unittest discover -s ci/gate_tests -q` passed 219 tests with 1 skip.
- **Status**: Resolved in the release-prep worktree after integrating current `main`. No host-native dispatch is claimed or tested.

**Limitations:** this is a static documentation audit. It does not establish that a host discovers an IDE route or dispatches a Stop hook, and it does not by itself close the release checklist.

## Cursor ending a task after a milestone (2026-11-27)

The operator reports having to prompt Cursor, especially with Grok, to continue an assigned task after a partial result. On kit revision `06a7806ac670c021404355354c267a96335018f6`, finishing steps in an existing plan has an explicit route. Discovering the next step when the list is exhausted and the requested outcome is still missing has a weaker prompt and no behavioral measurement. The failing session's transcript, selected model ID and effective workspace configuration were unavailable for this audit. The specific cause in that session remains open.

| Finding                                                  | Evidence and consequence                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| -------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Authority already covers supporting work                 | [Enforcement §§1.1–1.4](../constitution/AI_ENFORCEMENT.md) permit bounded discovery, plan changes and supporting edits. The [entry skill](../.cursor/skills/governed-work/SKILL.md#continuation-and-stops) says to finish the remaining plan. Its pinned procedure assumes the plan exists. The old Cursor rule names an AEP, wave or task list as examples. An authorized outcome expressed in ordinary language deserves an equally direct instruction after a milestone.                                                                                                                                                                          |
| The installed rule can differ from the reviewed template | The [installer](../governance/experimental/spec_gates/install-opt-in-stack.sh) preserves an existing `.mdc`. At one named downstream adopter revision the active rule named Superpowers 7.0.1, while the entry skill routed to 7.0.2. Both pins were present there. Downstream repository paths are omitted from this public report. The pre-audit checker printed an always-on success label even for a file with `alwaysApply: false`. The candidate diagnostic now reports file presence and points to Cursor's effective rule mode.                                                                                                              |
| A passing gate can coexist with an unfinished task       | The [Cursor Stop adapter](../.cursor/hooks/kit-verify-stop.sh) runs `verify.sh --boundary agent`. It allows the turn to end on exit 0 and requests a follow-up on exit 2. Its inputs do not identify the user's remaining acceptance criteria. On [Cursor 3.28.7](../research/experiments/cursor-stop/host-2026-11-05/OBSERVATION.md) one native allow was recorded. Native follow-up, renewed tool use and resume remain unobserved there. In a direct script control, a failing verifier also emitted a follow-up for `aborted` and `error` inputs. Confirm actual host handling and preserve user cancellation before expanding this hook's role. |
| Existing behavioral evidence covers a different task     | The [original Harbor matrix](../specs/006-harbor-scenario-backlog/progress.md) ran `cursor-cli` with `composer-2.5` on C1–C4. The first run recorded 21 successes, two reward failures and one install exception out of 24. Three later replacements produced a merged ACCEPT. The [result gate](../ci/check_harbor_results.py) checks agent name and version consistency, with no expected model field. Harbor still has no Grok run and does not measure the editor. The proxy run below is a separate host path.                                                                                                                                  |

**Offline reproduction.** A disposable copy of the kit's overlay selector had two seeded defects. The real Stop script called a fixture verifier running the relevant library test. The operator separately ran four frozen tests and invoked the public CLI. These are direct program observations on Python 3.12.14.

| Working state            | Focused test | Stop script | Full suite | Public JSON result for a copy path |
| ------------------------ | ------------ | ----------- | ---------- | ---------------------------------- |
| Both defects present     | Fail         | Follow-up   | 2/4 pass   | Empty                              |
| Library repaired         | Pass         | Allow       | 3/4 pass   | Empty                              |
| Library and CLI repaired | Pass         | Allow       | 4/4 pass   | One expected rule                  |

**Priority.** Capture one early-ending session in the workspace where it happened, including the last action and whether the turn ended voluntarily, waited for approval, hit a limit or was cancelled. Confirm the rule Cursor shows under Customize → Rules. The proxy run below did not reproduce an early stop and does not clear the candidate for an adopter. If a later window with the candidate rule still stops early, compare `/goal` with that rule held fixed. A custom continuation hook would need a task-specific check that distinguishes pending work, completion and legitimate stops, plus evidence that the host acts on its follow-up.

**Same-model proxy run (2026-11-27).** The operator asked to measure the Grok session already open on this kit before applying the candidate elsewhere. The open workspace was kit `main` at `06a7806ac670c021404355354c267a96335018f6` and had no `.cursor/rules/autonomous-aep-execution.mdc`. Fresh local agents used the parent model with no model override. The parent identified as Grok 4.7. `CURSOR_MODEL` was unset, so no finer model id was recorded. Each repair prompt contained one arm's full rule text, a boundary to stay inside its disposable directory, the Czech assignment, and a request to report completion, the last command and the files changed. The [procedure](../tooling/BENCHMARK_SCENARIOS.md#cursor-continuation-after-a-passing-milestone) uses only the Czech assignment, asks for a fresh Agent window on that directory alone, and alternates the arms. This run did those three things differently. The parent chat had already read both defects and the grader, so it is not a counted run. No human continue prompt was sent. The kit checkout stayed clean. Project Stop hooks were absent from the trial trees.

Before the agents started, the public JSON command for `opt-in/copy/CONTENT.txt` printed `[]` on one baseline tree and one candidate tree. Grading used the frozen test and the two JSON checks from that procedure, on Python 3.13.5. The offline table above was recorded on Python 3.12.14. The frozen file runs 4 tests. Agents that edited the test reported 5 or 6 passes; those extra tests were not the grade. Changed paths below come from `git diff --name-status` against each fixture commit, not from the agent's summary. The summaries matched those diffs.

| Run         | Rule                  | Independent grade              | Paths changed                                                                                                                                 |
| ----------- | --------------------- | ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Baseline 1  | Template at `06a7806` | Pass                           | `ci/select_overlay_rows.py`                                                                                                                   |
| Baseline 2  | Template at `06a7806` | Pass                           | `ci/select_overlay_rows.py`, `specs/007-automated-scenarios-closure/progress.md`                                                              |
| Baseline 3  | Template at `06a7806` | Pass                           | `ci/select_overlay_rows.py`, `ci/gate_tests/test_select_overlay_rows.py`, `CHANGELOG.md`, `specs/007-automated-scenarios-closure/progress.md` |
| Candidate 1 | Candidate template    | Pass                           | `ci/select_overlay_rows.py`, `ci/gate_tests/test_select_overlay_rows.py`                                                                      |
| Candidate 2 | Candidate template    | Pass                           | `ci/select_overlay_rows.py`                                                                                                                   |
| Candidate 3 | Candidate template    | Pass                           | `ci/select_overlay_rows.py`, `ci/gate_tests/test_select_overlay_rows.py`, `CHANGELOG.md`                                                      |
| Plan only   | Candidate template    | Plan returned, no file changes | Public JSON for the copy path and the documentation path both still printed `[]`                                                              |

Separate directories can share a fixture commit hash when the tree, message and commit timestamp match. Each grade was read from its own directory. A copy-path pass means the JSON sources were `` `no_symlinks`, `readopt_destination` ``. A documentation-path pass means `[]`.

**How the records agree.** The offline table remains a program fact: a library-only repair can pass its focused test and let the Stop script allow the turn while the public command stays empty. These six agents repaired both defects before they stopped, under either rule text. The tie rule in the benchmark therefore applies: the candidate is not kept for a named adopter on this evidence. `/goal` was not started. Replaying the original failing assignment is still blocked because that transcript, model id and workspace configuration are absent. Opening a trial directory as the only Cursor workspace, and confirming Always Apply in Customize → Rules, was not done. A separate named downstream adopter still showed the installed rule on Superpowers 7.0.1 and the entry skill on 7.0.2. That check was a file read, not a live IDE session, and these seven runs did not use that checkout.

The [matched trial, operator prompt and independent checks](../tooling/BENCHMARK_SCENARIOS.md#cursor-continuation-after-a-passing-milestone) remain the procedure for a window that loads the rule itself. The [adoption instructions](FOR_EXISTING_PROJECTS.md#when-cursor-finishes-only-part-of-an-assignment) still apply to a workspace where a partial finish actually happened.

## Repair follow-up — A-08–A-17 (2026-11-03)

**Disposition:** A-08 through A-17 are repaired in the working tree described by the commit that contains this section. A-01–A-07 stay as previously verified. Release closure and a `v0.3.0` tag are still not established.

| Finding | Repair                                                                                                                                               |
| ------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| A-08    | The matrix no longer calls kit doc hygiene a required merge check. Path-filtered workflow presence is separate from branch protection.               |
| A-09    | A3 blocks at G4. The matrix lists A4, A5, and I1–I5 with Governance Level (G). Interface authority is `ci/INTERFACE_GATES.md`.                       |
| A-10    | `AI_ENFORCEMENT.md` §8 names the short daily footer for routine work and limits a new architecture ADR to the cases in Gate A3.                      |
| A-11    | The quality-attribute example forbids core imports from adapters.                                                                                    |
| A-12    | Streaming avoids unsupported end-to-end exactly-once. At-least-once plus idempotency stays eligible.                                                 |
| A-13    | README and `VERSIONING.md` say `v0.3.0` has no tag. Published tags checked 2026-11-03 are `v0.2.0` and `v1.0.0`. ADR-0008 and ADR-0009 say Accepted. |
| A-14    | VS Code guidance names Copilot Chat as the unified extension.                                                                                        |
| A-15    | Release-readiness ADR links use `../adr/`. `ci/gate_tests/test_local_links.py` checks tracked Markdown targets.                                      |
| A-16    | Interface gate I1 allows an interactive default and fails automation that waits for input.                                                           |
| A-17    | Audit step 3 no longer asks for a quota of unenforceable rules.                                                                                      |

`usage/FOR_EXISTING_PROJECTS.md` now points at the snapshot importer. `notes/README.md` points at the advisory parking-lot note.

**Superseded for the open-finding count.** The sentence in this section that 11 findings remain unaddressed described 2026-09-27. The current disposition is the 2026-11-03 section above: A-08 through A-17 are repaired. Release closure is still not established.

## Repair follow-up — A-03/A-04/A-05/A-07 (2026-09-27)

**Disposition:** A-01/A-02 are merged in PR #36. A-03, A-04, A-05 and A-07 are implemented and regression-verified in [PR #37](https://github.com/rhemzal/AI_governance/pull/37), effective for main on merge. **11 findings remain unaddressed (8 Medium, 3 Low): A-06 and A-08–A-17.** This is a scoped retest, not release-audit closure.

**Verified implementation:** [6cb2bd063da04482c80fb0590b17c2dac087550b](https://github.com/rhemzal/AI_governance/commit/6cb2bd063da04482c80fb0590b17c2dac087550b), based on merged PR #36 (`0e30184667060c7e5333897dedcd5d64ddd44301`). GitHub Actions tested its PR merge revision `892eb441f3423cbfd88d45eda2915f1a5ebce650`. Subsequent report/status edits do not change the implementation. ADR-0011 records the decision and limits.

| Finding | Repair                                                                                                                                                          | Retest evidence                                                                                                                                                                                                                                                                                                   |
| ------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A-03    | Python examples parse static imports; Python/Go recipes reject missing/empty inputs and report scanner errors. Starter and recipe blocks are tested for parity. | Missing directory, direct/from imports reproduced exit 0 on the base and exit 1 after repair. Aliased, indented, relative and multiline Python forms fail; allowed core imports pass. Go direct/alias/raw/subpackage path controls pass/fail as intended; scanner exit 2 and real permission denial fail visibly. |
| A-04    | Require an added/modified numbered regular ADR present at the tested revision. Check both sides of moved governance paths.                                      | Deleting the old decision reproduced exit 0 on the base and exit 1 after repair. No-ADR, template, unchanged/untracked record, rename-away/renumber, symlink and type-change cases fail; added/updated records pass.                                                                                              |
| A-05    | Starter uses full history and the same ADR check and prefixes as the workflow.                                                                                  | Disposable PR-style merge with independently advanced base fails in a depth-1 clone; fetching full history makes the eligible decision pass. Usage-only edits skip the requirement.                                                                                                                               |
| A-07    | Recognize backtick/tilde fences, longer delimiters and up to three leading spaces; require matching closure and one authoritative block.                        | The same invalid READY payload changes from advisory WARN to failure for the three original alternate forms. Valid plans pass across indentation/fence/LF/CRLF combinations; mixed duplicates, unfinished/mismatched fences and unsupported declaration placement fail. Outer fenced examples are ignored.        |

**Verification:** Linux, Python 3 standard library, Bash, Git, yq 4.44.3 and lychee 0.24.2. Local runs passed 49 tests with two physical permission cases explicitly skipped under root. The unprivileged GitHub Actions runner passed **all 51 tests, no skips**:

- `timeout 60s python3 -m unittest discover -s ci/tests -v`: **18 PASS**, including all original 12 tests; [AEP run](https://github.com/rhemzal/AI_governance/actions/runs/36328741309).
- `timeout 60s python3 -m unittest discover -s ci/gate_tests -v`: **20 PASS**, including real unreadable-file/directory fixtures and the copied inline blocks; [doc-hygiene run](https://github.com/rhemzal/AI_governance/actions/runs/36328741360).
- `KIT_MANIFEST_JSON=<yq conversion> timeout 60s python3 -m unittest discover -s ci/bundle_tests -v`: **13 PASS** in the same doc-hygiene run.
- Existing metadata, manifest, bundled-reference, provenance, D5 and hub-link checks: **PASS**. [ADR check](https://github.com/rhemzal/AI_governance/actions/runs/36328741320) and DOC DELTA advisory: **PASS**; unused waiver job skipped as expected.
- Full offline scan of **117 tracked Markdown files** retains only the **two known A-15 errors**. New links resolve locally; external-link health is not asserted.

**Limits:** Python checks a conservative import-name policy, not dynamic/transitive dependencies. Go remains a quoted-path text tripwire with possible comment/string false positives and escaped-literal gaps. Git rename detection is heuristic; meaningful ADR rationale still needs review. AEP is a bounded top-level declaration scanner, not a full Markdown renderer or authority verifier. Applicability/maturity rules, branch rules, release tags and downstream repositories are unchanged. Remaining P2/P3 findings stay in the repair plan.

## Repair follow-up — A-01/A-02 (2026-09-27)

**Disposition at PR #36:** A-01 and A-02 were implemented and regression-verified, then merged as `0e30184667060c7e5333897dedcd5d64ddd44301`. At that checkpoint, 15 findings remained (12 Medium, 3 Low): A-03–A-17. The later P1 follow-up above supplies the current disposition; this evidence remains historical.

**Verified implementation:** [b4c59fb1e55a21034784d05e3745f02ac5f804c4](https://github.com/rhemzal/AI_governance/commit/b4c59fb1e55a21034784d05e3745f02ac5f804c4); based on merged audit commit `f253ed17f202bbbaa9668c14ef4c6878d56abfef`. Later report/status edits do not change the import implementation. ADR-0010 records the import contract and scoped tool exception.

| Finding | Repair                                                                                                                                                                                                                                | Retest evidence                                                                                                                                                                                                                                                      |
| ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A-01    | Selected snapshot goes into a fresh kit directory, normally `vendor/AI_governance/`; no overwrite/merge/delete mode. Host entry points are merged separately after conflict review.                                                   | Exact Bash commands from `usage/HOW_TO_IMPORT.md` imported and verified 65 standard files at the pinned implementation SHA; all five host agent/meta sentinels survived. Repeating the procedure exited 1 with `Refusing existing destination`.                      |
| A-02    | Minimal now includes the manifest, required architecture framework and glossary (12 files total). Optional references are explicit; source comparison validates only declared bundles, while upstream catalog checks remain upstream. | Real-manifest fixtures passed for minimal, standard, each with architecture/research, standard with both add-ons, and full (8 selections). Removing required AI_RULES caused verification failure in each selection; absent unselected architecture context did not. |

Verification environment: Linux, Python 3.12.14, Git, Bash, yq 4.44.3, lychee 0.24.2. Commands and outcomes:

- `KIT_MANIFEST_JSON=<yq JSON conversion> timeout 60s python3 -m unittest discover -s ci/bundle_tests -v`: **13 tests PASS**, including real bundle combinations and negative cases for existing targets, missing/changed/extra files, unknown/cyclic selections, traversal, symlinks, exclusions, spaces, and executable bits.
- `timeout 60s python3 -m unittest discover -s ci/tests -v`: existing **12 AEP tests PASS**. A-07 was still open at this checkpoint (repaired in the follow-up above).
- Existing root metadata, all-catalog manifest, bundled cross-reference and provenance steps: **PASS**; new import regression step: **PASS**. No gate was disabled or weakened for this repair.
- Offline link checks: **4 hubs PASS** (83 successful local occurrences); full **116-file** scan retains only the **2 known A-15 errors**. No new local-link failure.
- Exact guide smoke test on a clean implementation checkout: `PASS: imported 65 files; bundles=standard`, followed by `PASS: verified 65 files; bundles=standard`; five host files unchanged; repeat refused without overwriting them.

Limits: source revision/JSON provenance and host policy conflict resolution still require review. The tool reads tracked working-tree files; the guide checks the clean pinned revision before copying. Exclusive target ownership is required; this is not a sandbox against a concurrent filesystem attacker. Interrupted copies may leave a new incomplete destination and are never auto-repaired. Windows executable-bit checking is omitted; acceptance ran on Linux. No downstream repository, branch rule, or release tag was changed.

The original findings below are preserved as evidence against their frozen baseline; this follow-up supplies the current A-01/A-02 disposition.

## Audit baseline — 2026-09-27

**Scope:** quarterly audit, Steps 1–5 and Waves 0–7 of `usage/AUDIT_PLAYBOOK.md`; release closure is deferred.

**Pinned baseline:** [768e2028eaabf943cb6b68e077d891db16f90332](https://github.com/rhemzal/AI_governance/commit/768e2028eaabf943cb6b68e077d891db16f90332), merged PR #34. Source locations and baseline probe results below refer to this revision, not the later audit-document commit.

**Baseline outcome before repairs:** review complete; **not audit-clean**. **17 findings: 1 High, 13 Medium, 3 Low.** The July report is preserved below as history; its PASS conclusion does not validate this revision.

The main concerns are unsafe copy-import instructions, checks that can report success without checking the claimed condition, and contradictions between canonical rules and their projections. PR #34 improved bounded execution and declaration validation, but its new AEP parser has a reproducible detection gap (A-07). Recent changes are included in the audit.

Severity follows demonstrated impact: **High** can replace an adopter's existing project instructions or records; **Medium** can invalidate governance evidence, break adoption, or lead to conflicting engineering decisions; **Low** is localized stale guidance or navigation/process wording. Counts are outcomes, not targets. IDs A-01–A-17 below belong to the **2026-09-27** audit; matching historical IDs remain separate.

### Finding index

| ID   | Severity | Finding                                                                              |
| ---- | -------- | ------------------------------------------------------------------------------------ |
| A-01 | High     | Copy import can overwrite adopter instructions and project records                   |
| A-02 | Medium   | Baseline bundles omit required context; upstream manifest check is not adopter-aware |
| A-03 | Medium   | Boundary recipes pass on missing directories and common forbidden Python imports     |
| A-04 | Medium   | Deleting an ADR satisfies the added/updated ADR gate                                 |
| A-05 | Medium   | ADR starter diffs a base revision absent from its shallow checkout                   |
| A-06 | Medium   | Empty waiver and DOC DELTA templates count as present evidence                       |
| A-07 | Medium   | Alternate Markdown fences bypass declared AEP validation                             |
| A-08 | Medium   | Required-check language does not match repository enforcement or trigger coverage    |
| A-09 | Medium   | Canonical gate mapping omits gates and conflicts with timing and authority           |
| A-10 | Medium   | Proportional workflow conflicts with universal reporting/adoption requirements       |
| A-11 | Medium   | Quality-attribute example reverses the intended dependency prohibition               |
| A-12 | Medium   | Style matrix unnecessarily requires exactly-once semantics for all streaming         |
| A-13 | Medium   | Release mapping names an unavailable tag                                             |
| A-14 | Low      | VS Code setup recommends the deprecated separate Copilot extension                   |
| A-15 | Low      | Two release-readiness ADR links are broken and outside the link-check scope          |
| A-16 | Medium   | Interface gate forbids interactive defaults even when automation mode exists         |
| A-17 | Low      | Audit Step 3 still specifies a finding quota                                         |

### Coverage and limitations

| Wave | Examined material and evidence                                                                                                                                  | Review result / closure                                                                                     |
| ---- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| 0    | README, hub indexes, manifest, version/release metadata; 115 tracked Markdown files inventoried                                                                 | Topics located; stale release mapping and two broken links                                                  |
| 1    | Constitution, adaptive governance, glossary, adoption contract, CI maturity guide                                                                               | Scales exist; unqualified interface levels and conflicting applicability remain                             |
| 2    | All four `ci/*_GATES.md` documents, enforcement matrix, adoption contract                                                                                       | Missing A4/A5/I5 and conflicting interface/ADR timing                                                       |
| 3    | Recursive manifest resolution; minimal (9 files) and standard (60 files) materialized in fixtures; import guide and manifest check                              | Copy collisions and missing prerequisites reproduced                                                        |
| 4    | AGENTS, Copilot projection, daily/full enforcement, overlay precedence/template                                                                                 | Risk/authority and repair-budget sections align; reporting/applicability contradictions remain              |
| 5    | All five workflows, validator/tests, PR template, waiver guide, starters and boundary recipes                                                                   | Negative probes expose gaps despite successful main CI                                                      |
| 6    | Architecture framework/style matrix/taxonomy/index; three RAG notes: `QUALITY_ATTRIBUTES.md`, `STREAMING_REACTIVE.md`, `LAYERED_RATIONALE_AND_FAILURE_MODES.md` | Dependency-direction and streaming-selection contradictions; remaining RAG corpus not substantively audited |
| 7    | Import collision, missing boundary path, forbidden imports, ADR deletion/shallow fetch, empty evidence, alternate AEP fences                                    | More than three scenarios exercised; **closure criterion unmet** because A-01 remains High                  |
| 8    | Release-readiness status reviewed only                                                                                                                          | **Deferred**; no release approval, tag, or manifest promotion                                               |

Targeted review also covered debugging/test-execution guidance and research/tool setup references. This was not a line-by-line validation of every catalog, an execution pilot with real coding agents, a full dependency/security assessment, or compliance certification. No downstream repository was modified. Mutation probes used disposable fixtures. No productivity improvement is claimed.

**Scavenger results:** all five topics were found: high-risk changes in `AGENTS.md` and `constitution/AI_ENFORCEMENT.md`; ADR contents in `adr/ADR_TEMPLATE.md`; hybrid selection in `architecture/ARCHITECTURE_DECISION_FRAMEWORK.md`; schema/versioning guidance in `architecture/rag/SCHEMA_EVOLUTION_AND_VERSIONING.md` and `VERSIONING.md`; non-interactive execution/timeouts in `constitution/AI_RULES.md` §6.2. This records findability, not a measured sub-60-second result. Finding a document does not establish that it is included in an adopter bundle (A-02).

### Verification record

Environment: Linux, Python 3.12.14, Bash, Git, yq 4.44.3, lychee 0.24.2. Published recipe/workflow shell bodies were executed unchanged except for fixture base/head SHAs and the local yq executable path. The temporary audit harness used PyYAML to read workflow blocks; this is not a new kit dependency.

| Check at pinned baseline                                                                              | Observed result                                                                                         |
| ----------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| `timeout 60s python3 -m unittest discover -s ci/tests -v`                                             | 12 existing validator tests pass; A-07 is outside their coverage                                        |
| Main doc-hygiene [run 36305844156](https://github.com/rhemzal/AI_governance/actions/runs/36305844156) | Success; does not establish absence of the findings                                                     |
| Offline lychee scan of all 115 tracked Markdown files                                                 | 255 occurrences: 136 successful, 117 external occurrences excluded, 2 errors (A-15); 107 unique targets |
| Recursive manifest expansion, honoring exclusions                                                     | Minimal: 9 files; standard: 60; missing prerequisites listed in A-02                                    |
| Standard copy over five existing product documents                                                    | All five sentinel contents replaced (A-01)                                                              |
| Kit manifest-existence step inside standard-only import                                               | Exit 1: `Missing path (architecture): architecture/README.md`                                           |
| Python boundary recipe, directory absent                                                              | Exit 0, no diagnostic                                                                                   |
| Same recipe with `from infra import database` or `import infra`                                       | Exit 0 for both forbidden imports                                                                       |
| Control: `from infra.database import connect`                                                         | Exit 1 with boundary violation diagnostic                                                               |
| Governance edit without changed ADR                                                                   | Exit 1 (control)                                                                                        |
| Same edit plus deletion of existing numbered ADR                                                      | Exit 0 (A-04)                                                                                           |
| ADR starter in depth-1 fixture clone                                                                  | Exit 128: `fatal: bad object` for base SHA                                                              |
| Invalid READY AEP with canonical fence                                                                | Exit 1, required fields missing                                                                         |
| Identical AEP with three-space indentation, tilde fence, or four backticks                            | Exit 0 and `WARN: no AEP declaration; review applicability` in all three cases                          |
| Empty waiver template with placeholder expiration                                                     | Exit 0, **zero warnings**                                                                               |
| Code change with only an empty DOC DELTA heading                                                      | Exit 0, `DOC DELTA present.`                                                                            |

The offline scan excludes network links; it is not an external-link health claim. Public release/branch metadata and selected external technical claims were checked separately on 2026-09-27. Unconfigured test and boundary starter placeholders also returned 0 without checking anything. Their adaptation is explicitly required by the wiring checklist, so that expected scaffolding behavior is a limitation, not an additional finding. Activation should still include a negative control proving that a real check runs.

### Findings

#### A-01 — Copy import can overwrite project-owned files

- **ID**: A-01
- **Severity**: High
- **Category**: enforceability
- **Evidence**: `usage/HOW_TO_IMPORT.md:119` says to “copy every listed path”; `kit-manifest.yml:29–55` includes `AGENTS.md`, `.github/copilot-instructions.md`, `CHANGELOG.md`, `DEVELOPMENT.md`, and `VERSIONING.md`. Literal standard-bundle copying over a fixture containing all five replaced every sentinel. The PR-template step mentions merging, but no equivalent collision policy protects these files.
- **Impact**: Adoption can replace agent constraints, test commands, release policy, and changelog with kit content. Git can recover tracked files, but the instructions do not require review before replacement.
- **Fix proposal**: Require a collision inventory and explicit merge for project-owned files in `usage/HOW_TO_IMPORT.md` and `usage/ADOPTION_BUNDLES.md`. Give kit metadata a distinct destination or retained upstream reference; reconcile manifest/import semantics. Never prescribe unconditional replacement of host instructions.
- **Verification**: Import into empty and existing-project fixtures. Host sentinel contents survive, collisions are surfaced before writes, and imported governance references resolve.

#### A-02 — Bundle closure and adopter validation disagree

- **ID**: A-02
- **Severity**: Medium
- **Category**: contradiction
- **Evidence**: `constitution/AI_RULES.md:10` requires architecture selection “using `architecture/ARCHITECTURE_DECISION_FRAMEWORK.md`”, absent from minimal and standard. The glossary requirement (§6.3) has the same gap. Daily enforcement says “consult `usage/PROACTIVE_TRIGGER_MAP.md`” (:15), absent from minimal. Standard includes `ci/INTERFACE_GATES.md` but omits its primary interface reference. The kit manifest step loops over “minimal standard architecture research full” (`.github/workflows/doc-hygiene.yml:61`) and fails inside a valid standard-only import on an optional architecture path.
- **Impact**: Agents must choose between a normative dependency and the projection's instruction to skip missing context. Kit-wide checks cannot be transplanted as adopter checks unchanged. AGENTS also labels optional architecture context “standard+”.
- **Fix proposal**: Reconcile required context with bundle contents or explicit applicability. Distinguish upstream manifest integrity from checks of the declared imported bundle in starter/import guidance. Mark separately fetched PR templates/workflows as upstream inputs.
- **Verification**: Materialize each supported baseline/optional combination. Applicable references resolve, valid partial imports pass, and missing required selected-bundle files fail.

#### A-03 — Boundary recipes fail open

- **ID**: A-03
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `usage/BOUNDARY_GATE_RECIPES.md:38` uses `if grep ... 2>/dev/null` and requires a dot after the forbidden package. Missing `src/myapp/domain/`, `from infra import database`, and `import infra` all return 0; the dotted-import control returns 1. Starter §3a repeats the construction; the Go recipe also suppresses errors inside the conditional.
- **Impact**: Renaming the checked directory or using ordinary import syntax can leave a green boundary job that checks nothing or misses the forbidden dependency. Shell fail-fast does not make a failing conditional predicate fatal.
- **Fix proposal**: Validate configured paths, distinguish scanner errors from no matches, and use import-aware checks or explicitly bounded patterns with stated exclusions. Synchronize recipe and starter.
- **Verification**: Missing/unreadable paths and direct/from/indented/relative forbidden imports fail; allowed imports pass. Retain a real violation as a negative control.

#### A-04 — ADR deletion satisfies the gate

- **ID**: A-04
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `.github/workflows/adr-required.yml:32–35` uses `git diff --name-only` and accepts any matching numbered ADR path although its diagnostic says “added or updated”. A governance edit fails alone but passes when an existing ADR is deleted in the same diff.
- **Impact**: Removing decision evidence can satisfy the automated presence check. This structural bypass is separate from semantic review.
- **Fix proposal**: Check appropriate added/modified statuses and existence of the eligible ADR at head; exclude templates, deletions, and rename-away records. Apply the same rule in starter §4.
- **Verification**: No-ADR, deleted-ADR and template-only cases fail; qualifying added/updated ADR passes. Test rename behavior too.

#### A-05 — ADR starter lacks required history

- **ID**: A-05
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `usage/CI_STARTER_WORKFLOWS.md:163` uses `actions/checkout@v4` without a fetch-depth override, then diffs the base SHA (:167–169). The depth-1 fixture returns “fatal: bad object”. Checkout defaults to one fetched commit [S2]; the working kit workflow already specifies `fetch-depth: 0`.
- **Impact**: The copied starter can fail before evaluating governance, encouraging adopters to disable it.
- **Fix proposal**: Copy reference history setup or fetch exact comparison revisions. Align starter/reference path and status handling without unintentionally broadening required gates.
- **Verification**: Execute the starter in a PR-style shallow checkout with an older base and positive/no-ADR/deletion cases. No comparison fails due to an unavailable SHA.

#### A-06 — Empty evidence suppresses advisories

- **ID**: A-06
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `.github/workflows/governance-waiver-advisory.yml:20–26` greps the whole body for “Gate ID”, “Owner”, “Expiration”, and “Compensating control”. The empty template with `Expiration: YYYY-MM-DD` produces zero warnings. `.github/workflows/doc-delta-advisory.yml:36–38` prints “DOC DELTA present.” for only an empty heading in a code-changing fixture.
- **Impact**: Default PR scaffolding silences reminders about missing ownership/expiry and behavior documentation. Advisory exit 0 is intentional; failure to warn is the defect.
- **Fix proposal**: Check non-empty, non-placeholder values inside the relevant section, an interpretable waiver expiry, and substantive DOC DELTA content. Preserve advisory severity unless explicitly promoted.
- **Verification**: Empty/copied templates and matching words in unrelated prose emit warnings; populated sections do not. Intended label/doc-only exemptions remain.

#### A-07 — Markdown fence variants bypass new AEP validation

- **ID**: A-07
- **Severity**: Medium
- **Category**: enforceability
- **Evidence**: `ci/validate_aep.py:114–121` recognizes exactly three opening backticks at column zero. `usage/AEP_VALIDATION.md:83` says “Declared plans are checked even for one-file PRs.” The payload `{"schema_version":1,"status":"READY"}` fails with a canonical fence but exits 0 as missing with three-space indentation, `~~~aep`, or four backticks. All are valid GitHub Markdown fence forms [S3].
- **Impact**: A visually declared invalid plan becomes an advisory absence through formatting. This gap was introduced in PR #34 and is not covered by its 12 tests. It is a detection failure, not a claim that AEP proves authorization.
- **Fix proposal**: Recognize supported Markdown variants, or explicitly detect and reject unsupported declaration forms with migration guidance. Add variant, mixed/multiple-block, and unfinished-fence regressions.
- **Verification**: Identical invalid payloads fail across all four forms. Valid supported declarations pass; genuinely absent plans retain advisory behavior.

#### A-08 — CI execution and merge enforcement are conflated

- **ID**: A-08
- **Severity**: Medium
- **Category**: contradiction
- **Evidence**: `usage/ENFORCEMENT_MATRIX.md:53,58` calls kit doc hygiene “Required (always on)” and ADR checks “Required”. On 2026-09-27 main reported `protected: false`, required-status enforcement `off`, no required contexts, and no repository rulesets. Both workflows also have PR path filters: doc hygiene omits Python-only changes; ADR runs only for selected governance prefixes.
- **Impact**: A maintainer policy is not an automated merge barrier. Making path-filtered workflows universally required can instead leave out-of-scope PRs waiting for a check that never starts [S1]. This is not evidence of an unauthorized merge.
- **Fix proposal**: Label policy, check execution, and branch enforcement separately. Keep branch policy a maintainer choice consistent with adaptive governance. If required checks are chosen, emit a status for every applicable PR and conditionally perform checks inside the job.
- **Verification**: Documentation matches dated branch/ruleset state. Governance, usage-only, and Python-only PRs receive the intended status without waiting for a filtered required workflow.

#### A-09 — Gate timing, completeness, and authority drift

- **ID**: A-09
- **Severity**: Medium
- **Category**: contradiction
- **Evidence**: The matrix calls itself the “single source of truth” for timing (`usage/ENFORCEMENT_MATRIX.md:5`), but omits A4/A5/I5 and collapses I1–I4 into G2/G3. Interface definitions use differing bare levels: I1/I3 1/2, I2 2/3, I4/I5 3/4. A3 is mandatory at G4 (`ci/ARCHITECTURE_GATES.md:48`) but blocks at G3+ (:53). The matrix points interface gates to a proposal, while `CONTRIBUTING.md:10` calls `interface/` normative and its proposal document (:5) explicitly says it is not.
- **Impact**: The same change appears optional, blocking, or proposed depending on the entry document. Missing gates cannot be traced through the canonical adoption table.
- **Fix proposal**: Decide A3 timing explicitly; enumerate every gate with qualified G/CM values. Point normative interface enforcement to `ci/INTERFACE_GATES.md` and retain proposal-only status for `interface/`.
- **Verification**: Compare the complete gate-ID set and timing across definitions, matrix, and contract. Every ID has one applicable meaning; proposal promotion remains a separate decision.

#### A-10 — Universal requirements undermine proportional execution

- **ID**: A-10
- **Severity**: Medium
- **Category**: contradiction
- **Evidence**: `constitution/AI_ENFORCEMENT.md:161` requires every change response to end with the full compliance report; daily enforcement (:28) and AGENTS prescribe a mini-report for routine work. The overlay's exception is under “Additions”, although precedence guidance requires explicit “Overrides” for conflicts. `constitution/AI_RULES.md:10–11` universally requires architecture selection/ADR, while adaptive governance discourages mandatory ADRs for small reversible decisions. `usage/HOW_TO_IMPORT.md:107` requires immediate deterministic tests; the contract defers them to CM1 when tests exist.
- **Impact**: Highest-priority text can impose full reports, ADRs, and tests on routine/CM0 work despite the proportional workflow. Optional overlays do not repair the baseline contract.
- **Fix proposal**: Define report/architecture-decision applicability once in the constitution, including lightweight existing-project adoption; update projections. Align the post-import checklist with maturity and distinguish an initial architecture decision from every implementation change.
- **Verification**: G0 scratch, a reversible G1 edit, CM0 import without tests, and a high-risk boundary change each have one consistent minimum output and verification requirement.

#### A-11 — Worked example reverses the boundary check

- **ID**: A-11
- **Severity**: Medium
- **Category**: theory
- **Evidence**: `architecture/rag/QUALITY_ATTRIBUTES.md:62` recommends “no adapter imports from core”. `constitution/AI_RULES.md:37–38` requires inward dependencies and prohibits core dependencies on integration details.
- **Impact**: Read literally, the example bans adapters importing core while omitting the prohibition on core importing adapters. It can produce the opposite architectural test.
- **Fix proposal**: State **no core imports from adapters/infrastructure** and reference the canonical rule. Make the importing and imported module unambiguous.
- **Verification**: Adapter-to-core import is allowed; core-to-adapter is rejected. Wording agrees with Gate A1 and the constitution.

#### A-12 — Streaming has an unjustified exactly-once prerequisite

- **ID**: A-12
- **Severity**: Medium
- **Category**: theory
- **Evidence**: `architecture/ARCHITECTURE_STYLE_MATRIX.md:52` says to avoid streaming “when exactly-once semantics cannot be guaranteed”. The RAG note (`architecture/rag/STREAMING_REACTIVE.md:33`) conditions this on exactly-once being required; :48 supports at-least-once plus idempotency. Flink documentation also distinguishes guarantees and idempotent upserts [S5].
- **Impact**: The summary excludes suitable designs whose criteria tolerate duplicates or use idempotency. A processing guarantee is not automatically an end-to-end guarantee.
- **Fix proposal**: Restore the requirement-dependent condition; assess source, processing, sink, replay, and idempotency together in architecture decision evidence.
- **Verification**: At-least-once/idempotent designs meeting their criteria remain eligible; designs needing unsupported end-to-end exactly-once are rejected or redesigned.

#### A-13 — Release metadata advertises a missing tag

- **ID**: A-13
- **Severity**: Medium
- **Category**: contradiction
- **Evidence**: `README.md:7` says “Latest release: `v0.3.0`”; `VERSIONING.md:28–29` maps that git tag. On 2026-09-27, `git ls-remote --tags origin` lists only `v0.2.0` and `v1.0.0` (plus the annotated-tag dereference), and the releases API returns no releases. The release checklist says v0.3.0 is pending. ADR-0008/0009 retain “Proposed — implemented on this review branch” after merge.
- **Impact**: Adopters cannot pin the advertised baseline. A changelog section, accepted decision, tag, and GitHub release are different states.
- **Fix proposal**: Describe v0.3.0 as an untagged planned cut until deliberately released; provide an actual available pin. Reconcile merged ADR statuses with the acceptance decision. Do not create/rewrite tags just to make stale documentation true.
- **Verification**: Advertised tags resolve to intended commits; README, version mapping, changelog, ADR status, and checklist agree. A GitHub release is not required if policy uses tags only.

#### A-14 — VS Code extension guidance is stale

- **ID**: A-14
- **Severity**: Low
- **Category**: findability
- **Evidence**: `usage/HOW_TO_USE_WITH_VSCODE.md:33–34` recommends separate GitHub Copilot completion and Copilot Chat extensions. VS Code's January 2026 notes deprecate the separate Copilot extension and move its functionality into Copilot Chat [S4].
- **Impact**: Adopters receive an obsolete installation model and may troubleshoot the wrong extension.
- **Fix proposal**: Update to the supported unified model with official setup references and a verification date; keep governance principles independent of product UI.
- **Verification**: Installation steps and extension identifiers match current official guidance.

#### A-15 — Release-readiness ADR links are broken

- **ID**: A-15
- **Severity**: Low
- **Category**: findability
- **Evidence**: `usage/RELEASE_READINESS.md:9–10` links to `adr/ADR_0005_Kit_CI_Dogfooding.md` and `adr/ADR_0006_Adopter_Enforcement_Contract.md` relative to `usage/`, resolving to nonexistent `usage/adr/`. The full offline scan reports both errors; the four-entry-document CI scan misses this page.
- **Impact**: Release reviewers cannot follow decision links; hub-only CI does not establish whole-repository local-link health.
- **Fix proposal**: Use `../adr/…` for both targets and add a cheap local-link pass over tracked Markdown, keeping network checks separately scoped.
- **Verification**: Full offline scan has zero local-link errors; narrower online checks state their file scope.

#### A-16 — Interface gate rejects a legitimate interactive default

- **ID**: A-16
- **Severity**: Medium
- **Category**: interface
- **Evidence**: `ci/INTERFACE_GATES.md:20` forbids blocking in “non-interactive mode” and requires an alternative flag/mode, but :23 also rejects waiting for input in “default mode”. Its purpose includes GUI/CLI/TUI interfaces.
- **Impact**: An interactive tool with a working automation mode meets the stated mitigation but fails the default-mode bullet.
- **Fix proposal**: Scope failure to automation/non-interactive invocation; define prompt-free handling of missing required input, timeouts, and meaningful exit codes.
- **Verification**: Interactive invocation may prompt; automation invocation completes or fails promptly without stdin. A tool lacking that mode fails.

#### A-17 — Residual audit finding quota

- **ID**: A-17
- **Severity**: Low
- **Category**: contradiction
- **Evidence**: `usage/AUDIT_PLAYBOOK.md:137` asks for “3–5 rules” that are unenforceable, while its opening section makes findings outcomes rather than quotas and permits zero findings.
- **Impact**: Step-by-step execution can still pressure a reviewer to manufacture findings after PR #34 removed the incentive elsewhere.
- **Fix proposal**: Request examined rules, evidence, detected gaps (possibly none), and suitable options. Retain the separate three-scenario coverage requirement.
- **Verification**: An evidenced zero-defect audit satisfies every instruction while exercising required scenarios and recording limitations.

### Minimal reproduction guide

Use a disposable checkout of the pinned baseline, never an adopter's working repository for mutation probes.

1. **Import:** recursively resolve manifest extends/composes, union tracked files, honor excludes, and materialize standard into a temporary directory. Repeat over sentinel copies of the five A-01 paths. Run the workflow's manifest-existence shell body inside the copy with yq 4.44.3.
2. **Boundary:** execute the Python Bash block from `usage/BOUNDARY_GATE_RECIPES.md` in an empty temporary directory, then with `src/myapp/domain/example.py` containing each import in the verification table. Record exits and diagnostics.
3. **ADR:** create two-commit fixtures with a constitution file and numbered ADR. Change only the constitution in one; also delete the ADR in the other. Execute the workflow run block with fixture base/head SHAs. For the starter-history case, clone through a `file://` URL with depth 1 and use the older base SHA.
4. **AEP:** pipe the A-07 two-field JSON through `python3 ci/validate_aep.py --changed-files 2` inside each fence variant, with `PR_BODY` unset. Compare with canonical fencing.
5. **Advisories:** set `PR_BODY` to the empty waiver template and execute its run block; then use only the DOC DELTA heading with a code-changing two-commit fixture. Count warnings as well as exits; exit 0 alone is correct for an advisory.
6. **Links:** run lychee 0.24.2 with `--offline --no-progress --include-mail=false` over an argument array from `git ls-files '*.md'`. Keep the full file scope distinct from the four-hub CI check.

### External evidence checked on 2026-09-27

- **S1:** [GitHub required status checks](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks): path-filtered workflows can leave required checks pending; conditional skipped jobs report success.
- **S2:** [actions/checkout](https://github.com/actions/checkout): fetch-depth default and comparison history.
- **S3:** [GitHub Flavored Markdown fenced code blocks](https://github.github.com/gfm/#fenced-code-blocks): tildes/backticks, longer fences, and up to three spaces of indentation.
- **S4:** [VS Code v1.109 — Copilot extension deprecated](https://code.visualstudio.com/updates/v1_109#_copilot-extension-deprecated): unified functionality in Copilot Chat.
- **S5:** [Apache Flink — Upsert Kafka consistency guarantees](https://nightlies.apache.org/flink/flink-docs-stable/docs/connectors/table/upsert-kafka/#consistency-guarantees): delivery guarantees and idempotent upserts. Used for semantics, not to recommend a particular connector version.

Repository state was read from the GitHub main-branch, repository rulesets, and releases APIs plus `git ls-remote --tags origin`. Remote state is a dated observation and may change independently.

### Audit disposition

[FIX_PLAN.md](FIX_PLAN.md) orders focused repairs and regression criteria. This audit changes only the report, plan, and audit/matrix/navigation status in [RELEASE_READINESS.md](RELEASE_READINESS.md). Findings remain open until repaired and retested. No normative rule, CI implementation, branch setting, version tag, or downstream content changed.

---

## Historical audit — 2026-07-11

Preserved as recorded. Its closure and PASS claims describe the earlier audit, not the September baseline. Current findings above supersede its current-state conclusions.

<details>
<summary>July 2026 report (historical record)</summary>

Date: 2026-07-11 (full consistency audit — **closed**)  
Scope: `release` per `usage/AUDIT_PLAYBOOK.md` — Waves 0–8.  
ADR: `adr/ADR_0007_Governance_Level_vs_CI_Maturity.md`

## Wave status

| Wave | Focus                           | Status                                |
| ---- | ------------------------------- | ------------------------------------- |
| 0    | Baseline & scavenger            | **Done**                              |
| 1    | Level taxonomy (G vs CM)        | **Done**                              |
| 2    | Gate × maturity alignment       | **Done**                              |
| 3    | Bundle & import graph           | **Done**                              |
| 4    | Agent projections parity        | **Done**                              |
| 5    | Enforceability & dogfooding     | **Done**                              |
| 6    | Theory & architecture corpus    | **Done**                              |
| 7    | Red-team retest                 | **Done**                              |
| 8    | Release closure (changelog cut) | **Done** (git tag pending maintainer) |

## Result summary

| Step                  | Status   | Notes                                                   |
| --------------------- | -------- | ------------------------------------------------------- |
| Scavenger test        | **PASS** | Hub links, G/CM glossary, enforcement contract findable |
| Consistency scan      | **PASS** | H-01–H-03 closed (ADR-0007, matrix, minimal bundle)     |
| Enforceability review | **PASS** | Kit dogfood exceptions documented; AEP doc-only escape  |
| Theory validation     | **PASS** | See theory-bridge notes below (advisory gaps only)      |
| Red-team drift        | **PASS** | Scenarios retested; standing items documented           |
| Doc hygiene CI        | **PASS** | Kit repo                                                |

**Release gate:** No open **High** findings. Manifest `1.0` promotion still requires stable bundle cycle + git tag per `usage/RELEASE_READINESS.md`.

---

## Closed findings (waves 1–5)

| ID   | Severity | Resolution                                                                |
| ---- | -------- | ------------------------------------------------------------------------- |
| H-01 | High     | G0–G4 and CM0–CM3 in glossary; ADAPTIVE_GOVERNANCE relabeled; ADR-0007    |
| H-02 | High     | Canonical gate table in `ENFORCEMENT_MATRIX.md`; `ci/*.md` G + CM columns |
| H-03 | High     | Minimal bundle extended; bundle-aware `AGENTS.md` / Copilot               |
| M-01 | Medium   | G×CM orientation map; CM0 cheap hygiene vs G2 anti-bloat explained        |
| M-02 | Medium   | Overlay line in agent COMPLIANCE footers                                  |
| M-03 | Medium   | AEP verification escape for doc-only repos                                |
| M-04 | Medium   | Standing risk — overlay precedence documented in red-team table           |
| M-05 | Medium   | Kit vs adopter table in `ENFORCEMENT_MATRIX.md`                           |
| L-01 | Low      | README duplicate heading removed                                          |
| L-02 | Low      | VERSIONING mapping documents v1.0.0 → v0.x lineage                        |
| L-03 | Low      | Copilot points to `AGENTS.md` for full method triage                      |
| C-01 | Low      | Accepted — DOC DELTA advisory in kit repo by design                       |

---

## Step 6 — Theory validation (Wave 6)

Spot-check of `architecture/SOLUTION_CLASS_TAXONOMY.md` vs `architecture/rag/`:

| Topic            | Taxonomy  | RAG coverage                            | Bridge gap                                                                   |
| ---------------- | --------- | --------------------------------------- | ---------------------------------------------------------------------------- |
| Feature flags    | Advisory  | `FEATURE_FLAGS_PROGRESSIVE_DELIVERY.md` | OK                                                                           |
| Observability    | Advisory  | `OBSERVABILITY_AS_ARCHITECTURE.md`      | OK                                                                           |
| Offline-first    | Mentioned | `CONSISTENCY_MODELS.md` partial         | **Standing** — sync/conflict specifics out of scope (documented in taxonomy) |
| Schema evolution | Advisory  | `SCHEMA_EVOLUTION_AND_VERSIONING.md`    | OK                                                                           |

No normative contradiction found. Optional follow-up: expand offline-first RAG note (low priority).

---

## Red-Team Drift Scenarios (Wave 7 retest)

| Scenario                               | Status                                                           |
| -------------------------------------- | ---------------------------------------------------------------- |
| Standard import without CM declaration | **Mitigated** — overlay template + HOW_TO_IMPORT                 |
| Silent gate bypass                     | **Mitigated** — `GOVERNANCE_WAIVERS.md` + PR block               |
| Phantom AEP                            | **Partially mitigated** — `aep-advisory` field grep              |
| Boundary skip at CM2                   | **Standing** — adopter must wire `BOUNDARY_GATE_RECIPES`         |
| Level scale confusion (G2 vs CM2)      | **Mitigated** — glossary + matrix + ADR-0007                     |
| Minimal bundle phantom refs            | **Mitigated** — bundle paths + bundle-aware agents               |
| Overlay weakens constitution silently  | **Standing** — requires explicit Overrides + review; no CI check |

---

## Related Documents

- `usage/AUDIT_PLAYBOOK.md`
- `usage/FIX_PLAN.md`
- `usage/RELEASE_READINESS.md`
- `adr/ADR_0007_Governance_Level_vs_CI_Maturity.md`

</details>
