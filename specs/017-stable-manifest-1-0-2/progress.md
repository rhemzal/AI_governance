# AEP-017 progress

## Initial branch trial

- Plan: `specs/017-stable-manifest-1-0-2/aep.md`
- Branch: `release/017-v1.0.2-manifest-candidate`
- Repair basis: `fix/016-installation-integrity` at `b032df9dacc03e569696e65cc82667c75cd231f5` (tree `b492ff6687d2453f7f796a7614096089e48ef9d7`)
- Candidate checks: `f9843e124cfe061c3c5a7335c13323ac60ccef22` (tree `38ec87512bb2c5655326c35477558fe8e98cb8f7`)
- PR #110: open, not merged. Planning branch remains the repair PR base.
- Published pin: signed `v1.0.1-manifest` at `bca99da0ee8b33d6b3c75b353beead84637d78eb`
- Proposed tag `v1.0.2-manifest`: absent locally and on the remote. No GitHub Release for that tag.

## Unblock decision

P0.1–P0.4 each have a tested repair, before/after controls, and ledger rows marked verified on the repair branch. AEP-017 is READY for candidate preparation. Signing, tag push, merge and publication stay unauthorized.

## Candidate checks

Linux, Python 3.13.5, Git 2.47.3, yq 4.44.3. Suites: 18 + 296 + 39 + 13 = 366, no skips. Nine copies and upgrades passed. File modes, licenses, ledger exclusion, usage-guide links, bundled cross-refs and neutrality passed. GitHub metadata: 26/26 reviewed targets public.

Isolated clean Tier C install completed with real pins and signature checks. Installed wrapper observed pass, fail and restore. Two-call upgrade from the signed pin activated the candidate and kept `.prev`. Default checker then reported a preserved Cursor skill still naming `v7.0.2`. Documented rollback restored the old snapshot bytes. Native IDE dispatch remains unverified.

## Decision at the evidence commit

**HOLD.** Candidate checks are recorded. Signing stays unauthorized until the revisions are on `main`.

## Local handoff after integration

**HOLD pending verification of the integrated tree.** [#110](https://github.com/rhemzal/AI_governance/pull/110)
and [#111](https://github.com/rhemzal/AI_governance/pull/111) reached main as
`0b346d7` and `cc80264`. The [#112 rerun](https://github.com/rhemzal/AI_governance/actions/runs/51930177549)
skipped the running-workflow test and hit the suite timeout during the engine probe.
The CI repair prepares Spec Kit before discovery. Keep the 366-test branch
observation above attached to `f9843e1`.

1. Fetch main and tags. Use a clean, detached worktree at the reviewed
   [#112](https://github.com/rhemzal/AI_governance/pull/112) merge. Record the full
   commit and tree outside that checkout. Check ancestry, compare the CI test
   tree with the merge tree and inspect any later drift on main. Verify the
   old signed pin and confirm the proposed tag and release are still absent.
2. Follow [AEP-017 sections 1–3](aep.md). Prepare the [pinned environment](../../DEVELOPMENT.md#local-verification-tool-agnostic)
   and put its bin directory first on PATH. Capture the four suite summaries,
   skips, full neutrality and offline probe. Verify that both the running-resume
   and engine tests executed. Reconcile all nine import and upgrade selections,
   real Tier C trials and release audit with this tree.
3. Close the upgrade gap in the disposable host. Preserve the stale Cursor
   entry as the failing control. Follow the [pin migration](../../usage/HOW_TO_IMPORT.md)
   for `.cursor/skills/governed-work/SKILL.md`. Change only its Superpowers
   path to `vendor/superpowers/v7.1.0`, preserve local instructions and verify
   checksums. Require a zero default checker exit, no missing components and
   a passing, failing and restored assertion through the saved command.
   Record strict-mode gaps separately. Check rollback against the original bytes.
4. Report HOLD with the first unresolved criterion, or READY FOR SIGNING
   with the exact main commit, tree, logs and limits per [section 4](aep.md).
   Keep the verdict outside the tested tree. Offline checks do not prove native
   IDE dispatch. Stop before signing, tagging, pushing or publishing.

## R1 targeted repair

- Plan: `specs/017-stable-manifest-1-0-2/aep-r1.md`
- Branch: `fix/017-r1-tierc-completeness`
- Base: `origin/main` at `806f55fe45bd5890f457b5c5d5c73436c2083473`, tree `6f2add6dac1e9092c1e0c13332124949650e15c6`
- Decision remains **HOLD**. This repair does not authorize signing, tagging, merge or publication.

Independent re-audit of that main tree reproduced an incomplete Superpowers identity passing the default checker, a failed pin checksum remaining advisory, and remaining broken local Markdown links in copied bundles.

Local repair on this branch: the default checker now inspects every Superpowers path plus the version string and pin commit, and treats a failed pin checksum as blocking. Copied-tree Markdown links in all nine selections resolve. Suites on the uncommitted repair tree: 18 + 299 + 39 + 13 = 369, no skips. Both Spec Kit engine tests ran. `kit-manifest.yml` is unchanged. Evidence: local repair logs bound to revision `e5ed7a4beaca614afd8518038317030bc23b4a97`. Signing stays unauthorized. The release decision stays **HOLD** until this repair is on `main` and re-verified.

Ruling: keep the existing default exit policy. A `[missing]` gap still exits 1 on a Tier C host or with `--strict`. The isolated upgrade host has those markers. Changing the non-Tier-C default exit would widen this repair past the audited install path.

Review: R1 repair diff. Re-graded the reviewer's Important exit-code notes as the existing Tier C contract. Deferred minors: no dedicated missing-`SHA256SUMS` fixture; only the first version and commit match in a skill file; pin constants duplicated in the checker and HOW_TO_IMPORT.

## Publication

Signed annotated tag `v1.0.2-manifest` (object `70b993568f4e5c3785afc878e1d7e62cfad95420`) points at commit `b677f8f77f38f4acc3fa61d4ab3c188e58f3d155`, tree `4c36949c3f30c76573e40b6397ac0a3a2b6f82b6`. Local `git tag -v` reported a good maintainer signature. GitHub reported `verified: true`. Wave 8 on the exact tag passed: 12 targeted tests, 39 bundle tests, full neutrality, and six offline Stop decisions. The [GitHub Release](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.2-manifest) is public, non-draft, non-prerelease and Latest. `published_at` is `2026-12-26T22:42:10Z`. Status: **PUBLISHED / VERIFIED**. Historical HOLD rows above stay unchanged.

An independent post-release audit confirmed the public release, signed tag object, commit, tree, and Wave 8 technical checks. It does not certify the timing of the original operator Wave 8 run.

A-55 remains open for the signed snapshot: `standard` and `full` copies from `v1.0.2-manifest` still contain candidate-status changelog, version mapping and readiness text. This `main` follow-up repairs the current pin wording and does not rewrite the tag.

R1-01 remains an open Medium repair: installer exit 0 can still accompany an incomplete Tier C install. This closeout does not implement that repair. R1-02 is closed in this follow-up by replacing the workstation path with a portable evidence identifier bound to the repair revision. The ledger no longer contains a local path.

## Related Documents

- [AEP-017 execution plan](aep.md)
- [AEP-017-R1 repair plan](aep-r1.md)
- [Candidate audit](../../usage/AUDIT_REPORT.md#v102-manifest-candidate-audit-2026-12-26)
