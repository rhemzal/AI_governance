# AEP-017 progress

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

## Decision

**HOLD.** Candidate checks are recorded. Signing stays unauthorized until the revisions are on `main`.

## Related Documents

- [AEP-017 execution plan](aep.md)
- [Candidate audit](../../usage/AUDIT_REPORT.md#v102-manifest-candidate-audit-2026-12-26)
