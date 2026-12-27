# Kit Versioning Policy

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it into another repository, keep this line to preserve traceability._

This policy helps consumers answer: **which kit version do I have, and what kind of update is this?**

## Version scheme

| Series   | Meaning                                                                                                                         |
| -------- | ------------------------------------------------------------------------------------------------------------------------------- |
| **0.x**  | Experimental. Breaking governance changes are allowed. Bundle composition and file layout may change.                           |
| **1.0+** | Stable adoption contract: bundle names, core file paths, and normative document roles remain compatible unless marked breaking. |

The kit version is recorded in:

- `kit-manifest.yml` → `version` (bundle manifest schema + kit release series)
- Git tags (recommended): `v0.1.0`, `v1.0.0`, …
- `CHANGELOG.md` (human-readable release notes)

Record **all three** in your import ADR when they differ (common on `main` between tags).

**Release sequence:** Stable manifest `1.0` was first published at [`v1.0.0-manifest`](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.0-manifest) (unsigned annotated tag; **left unchanged**). The current stable pin is signed [`v1.0.2-manifest`](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.2-manifest): same manifest schema version `1.0`, with public-neutral import scope (licenses selected; maintainer ledgers excluded; neutrality gate over all nine selections). The existing `v1.0.0` is a pre-bundle baseline, not the stable manifest release.

## Current release mapping

| Git tag                                  | Manifest `version`   | Adoption contract    | Notes                                                                                                                                                                                                                                                                                                                                                                                                             |
| ---------------------------------------- | -------------------- | -------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `v1.0.2-manifest` (published 2026-12-26) | `1.0`                | Stable               | Signed follow-up cut; tag commit `b677f8f77f38f4acc3fa61d4ab3c188e58f3d155`. Manifest schema unchanged. `standard` + `architecture` = 178 files. [GitHub Release](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.2-manifest). The signed snapshot still contains candidate-status mapping; current `main` records the published pin. Do not rewrite this tag, `v1.0.0-manifest` or `v1.0.1-manifest`. |
| `v1.0.1-manifest` (published 2026-12-21) | `1.0`                | Stable               | Signed follow-up cut; tag commit `bca99da0ee8b33d6b3c75b353beead84637d78eb`. Public-neutral bundles + license selection; `standard` + `architecture` = 174 files. [GitHub Release](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.1-manifest). Do not rewrite `v1.0.0-manifest`.                                                                                                                      |
| `v1.0.0-manifest` (published 2026-12-02) | `1.0`                | Stable               | Non-breaking promotion; tag commit `ce6abbaca58df9fa5a63291865a2e701acf3e2a7`; downstream `standard` + `architecture` copy verified (170 files). [GitHub Release](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.0-manifest); **unsigned** annotated tag (historical; unchanged). audit: [AUDIT_REPORT](https://github.com/rhemzal/AI_governance/blob/main/usage/AUDIT_REPORT.md).                    |
| `v1.0.0` (2025-12-31)                    | _(no manifest file)_ | Pre-bundle baseline  | Public-ready kit without `kit-manifest.yml` bundles.                                                                                                                                                                                                                                                                                                                                                              |
| `v0.2.0` (2026-07-05)                    | `0.2`                | Experimental (`0.x`) | Bundles, meta docs in `standard`, doc-hygiene CI reference, audit 2026-07-05.                                                                                                                                                                                                                                                                                                                                     |
| `v0.3.0` (published 2026-11-30)          | `0.2`                | Experimental (`0.x`) | Published experimental snapshot consolidating changes since `v0.2.0`; its own versioning note contains prepublication wording corrected by `v0.3.1`.                                                                                                                                                                                                                                                              |
| `v0.3.1` (published 2026-11-30)          | `0.2`                | Experimental (`0.x`) | Documentation-only correction to `v0.3.0` release status; the downstream adopter cycle remains open.                                                                                                                                                                                                                                                                                                              |
| `v0.3.2` (tag pushed 2026-12-02)         | `0.2`                | Experimental (`0.x`) | Main snapshot at `bdf606c`; release metadata correction and tagged adopter cycle follow in `v0.3.3`.                                                                                                                                                                                                                                                                                                              |
| `v0.3.3` (2026-12-02)                    | `0.2`                | Experimental (`0.x`) | The tagged downstream adopter cycle is complete; the post-adopter audit is recorded in the [upstream AUDIT_REPORT](https://github.com/rhemzal/AI_governance/blob/main/usage/AUDIT_REPORT.md). No GitHub Release or stable manifest promotion has been made.                                                                                                                                                       |
| `main`                                   | `1.0`                | Stable               | Development branch; may include unreleased changes. Pin `v1.0.2-manifest` for the current stable contract (or an older signed pin only when required); do not treat an untagged branch as a release.                                                                                                                                                                                                              |

**Rule:** Pin imports by **git tag and/or commit SHA**. Read `kit-manifest.yml` `version` from the **same** commit you copy or submodule-pin. Do not mix a release tag with a manifest from a newer branch.

The signed `v1.0.2-manifest` tag is the current stable pin for selected bytes. Its copied `CHANGELOG.md`, `VERSIONING.md` and `usage/RELEASE_READINESS.md` still describe the candidate, because those files were frozen at signing. Use this `main` mapping for the published status. A later `main` edit cannot change the signed snapshot. See A-55 in `usage/AUDIT_REPORT.md`.

A future snapshot can name its intended tag and point to GitHub Releases for verification. Keep the publication date, final commit and Latest confirmation for the follow-up. Do not treat a prepared mapping as proof that the tag was signed or published.

When the branch you consume is ahead of the latest tag, treat **Unreleased** changelog entries as the delta from the last tag until a new tag is published.

## After you import

Record the import in an ADR (see `usage/HOW_TO_IMPORT.md` → Governance Versioning):

- import date
- bundle(s) imported (`minimal`, `standard`, `architecture`, `research`, `full`)
- source tag and/or commit SHA
- whether you use Copy, Submodule, or Fork

Example ADR fields:

```text
Kit: AI_governance
Bundle: standard + architecture
Source: tag v0.2.0 (commit abc1234)
Manifest version: 0.2
Strategy: Copy
```

## Upgrade decision guide

| Changelog label          | Action for importers                                                                            |
| ------------------------ | ----------------------------------------------------------------------------------------------- |
| **Advisory-only**        | Optional refresh. No rule enforcement change expected.                                          |
| **Import bundle change** | Review `kit-manifest.yml` and `usage/ADOPTION_BUNDLES.md`; adjust copied paths or overlay.      |
| **Governance-impacting** | Read affected `constitution/` / `ci/` docs; update local overlay if needed; rerun verification. |
| **Breaking rule change** | Treat as a governance dependency upgrade: ADR required, diff review, re-validate CI/doc gates.  |

## Submodule / fork consumers

- **Submodule:** pin SHA; upgrade via PR with changelog review and a doc hygiene review appropriate for the downstream repository.
- **Copy:** re-copy changed paths or merge manually; preserve provenance banners; record old → new version in an ADR.
- **Fork:** maintain your own tags; document upstream cherry-pick policy.

## Relationship to manifest `version`

`kit-manifest.yml` `version` tracks the **manifest schema and bundle contract**, not every doc edit.

- Manifest `0.1` → initial bundle definitions (`minimal`, `standard`, `architecture`, `research`, `full`)
- Manifest `0.2` → `standard` includes root meta docs (`kit-manifest.yml`, `VERSIONING.md`, `DEVELOPMENT.md`, `CHANGELOG.md`); manifest schema bump only (bundle names unchanged)
- Future manifest bumps should appear in `CHANGELOG.md` under **Import bundle change**

## Related Documents

- `CHANGELOG.md`
- `kit-manifest.yml`
- `usage/HOW_TO_IMPORT.md`
- `usage/ADOPTION_BUNDLES.md`
- `adr/ADR_TEMPLATE.md`
