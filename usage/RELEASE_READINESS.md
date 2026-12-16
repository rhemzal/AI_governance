# Release Readiness (Manifest 1.0)

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it into another repository, keep this line to preserve traceability._

Checklist for promoting `kit-manifest.yml` from experimental `0.x` to stable adoption contract **`1.0`**. See `VERSIONING.md` for version semantics.

## Release sequence

Stable manifest `1.0` is published at [`v1.0.0-manifest`](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.0-manifest), commit `ce6abbaca58df9fa5a63291865a2e701acf3e2a7`. The release followed the completed tagged adopter cycle and post-adopter audit on experimental `v0.3.3`, and promotes the existing manifest contract without changing its structure, bundle names, or selected paths. A downstream copy adopter has since verified the stable tag's `standard` + `architecture` snapshot (170 files); see the [upstream audit report](https://github.com/rhemzal/AI_governance/blob/main/usage/AUDIT_REPORT.md) ([MAINTAINER_LEDGERS.md](./MAINTAINER_LEDGERS.md)). Downstream repository and commit identifiers are omitted from this public kit documentation. Do not treat experimental tags as stable-contract evidence or reuse the historical pre-bundle `v1.0.0` tag.

## Preconditions (all required)

- [x] **Enforcement dogfood (phase 1)** — `doc-hygiene`, `aep-advisory`, `adr-required` ([ADR-0005](../adr/ADR_0005_Kit_CI_Dogfooding.md))
- [x] **Adopter contract (phase 2)** — `usage/ADOPTION_ENFORCEMENT_CONTRACT.md`, `GOVERNANCE_WAIVERS.md`, `BOUNDARY_GATE_RECIPES.md` ([ADR-0006](../adr/ADR_0006_Adopter_Enforcement_Contract.md))
- [x] **Extended CI dogfood** — `doc-delta-advisory`, `governance-waiver-advisory`; enhanced AEP field checks; D5 **error** mode in `doc-hygiene`
- [x] **Reference tooling adoption** — `ci/import_bundle.py --check` verified the exact 170-file `standard` + `architecture` snapshot in the merged adopter against `v0.3.3`. The adopter remained CM0 with CI paused, so it did not activate the optional AEP validator or inline boundary/ADR gates; their upstream regression suites were run for this audit.
- [x] **Audit clean** — the 2026-12-02 post-adopter release audit rechecked Steps 1–5 and Waves 0–7 against `v0.3.3`; A-54 was resolved and no open High finding remains. Coverage and limitations are recorded in the [upstream audit report](https://github.com/rhemzal/AI_governance/blob/main/usage/AUDIT_REPORT.md).
- [x] **Bundle stability** — the selected `standard` + `architecture` paths and bytes remained pinned to `v0.3.3` through the tagged adopter cycle; the merged copy passed read-only verification.
- [x] **Enforcement matrix** — current gate mappings distinguish policy and check execution from actual branch enforcement; `main` is not protected, consistently with the documented status.
- [x] **Navigation** — README/debugging/adopter routing retained; `ci/gate_tests/test_local_links.py` passes for tracked Markdown links. External hub-link checking was unavailable locally.
- [x] **Stable release publication** — annotated tag `v1.0.0-manifest` and its non-prerelease [GitHub Release](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.0-manifest) are published; the exact-tag Wave 8 audit is recorded below. Tag signature was not required at that cut; see **Signing** below for the next stable release.

## Stable manifest 1.0 release cut steps

1. [x] After the completed `v0.3.3` tagged adopter cycle and all preconditions above, move `CHANGELOG.md` **Unreleased** entries into a dated stable version section.
2. [x] Update `VERSIONING.md` **Current release mapping** and the `main` manifest mapping.
3. [x] Bump `kit-manifest.yml` `version` to `1.0`. This is a non-breaking promotion from `0.2`: the manifest structure, bundle names, and selected paths are unchanged.
4. [x] Create annotated tag `v1.0.0-manifest` at commit `ce6abbaca58df9fa5a63291865a2e701acf3e2a7`; do not reuse historical pre-bundle tag `v1.0.0`.
5. [x] Re-run Wave 8 release closure against the exact tag; record its SHA, coverage, verification, and result in the [upstream audit report](https://github.com/rhemzal/AI_governance/blob/main/usage/AUDIT_REPORT.md). Waves 0–7 remain covered by the preceding post-adopter audit on `v0.3.3`.
6. [x] Publish the non-draft, non-prerelease [GitHub Release for `v1.0.0-manifest`](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.0-manifest) after tag verification and the post-tag audit.

## Post-release adopter follow-up

- [x] The downstream copy adopter pinned `v1.0.0-manifest` at `ce6abbaca58df9fa5a63291865a2e701acf3e2a7`, manifest `1.0`, and bundles `standard` + `architecture`. A read-only selected-source comparison verified all 170 files. The downstream project and commit identifiers are intentionally omitted; details and verification boundaries are recorded in the [upstream audit report](https://github.com/rhemzal/AI_governance/blob/main/usage/AUDIT_REPORT.md).

## Signing (required for the next stable release)

Annotated stable tags **must** carry a cryptographic signature (GPG or Sigstore)
before the matching GitHub Release is published. Verify with `git tag -v <tag>`
or the equivalent Sigstore policy check and record the method in the Wave 8
audit entry.

**Current gap:** `v1.0.0-manifest` is an annotated tag **without** a signature
(`git tag -v v1.0.0-manifest` → `error: no signature found`). Do not treat that
tag as a model for future stable cuts. Re-signing an already-published tag
requires an explicit maintainer release decision (new tag or documented
exception); this checklist does not authorize rewriting published history.

## Explicitly deferred past 1.0

| Item                                                        | Decision                                                                                                                                     |
| ----------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `interface/` normative promotion                            | Stay **proposal** until separate ADR                                                                                                         |
| General-purpose repository script pack / agent orchestrator | **Deferred**; ADR-0009/0010 permit scoped AEP validation and bundle import/verification; ADR-0011 adds only inline-check regression fixtures |
| Boundary gate in kit repo                                   | N/A                                                                                                                                          |
| Full AEP semantic CI parser                                 | **Deferred**; structural JSON validation + independent review                                                                                |
| Compliance certification                                    | Out of scope                                                                                                                                 |
| Re-sign published `v1.0.0-manifest`                         | **Deferred** pending maintainer release decision; future stable tags must be signed at cut time                                              |

## Related Documents

- `VERSIONING.md`
- `CHANGELOG.md`
- `usage/AUDIT_PLAYBOOK.md`
- `usage/MAINTAINER_LEDGERS.md` (pointers to upstream-only `AUDIT_REPORT.md` / `FIX_PLAN.md`)
- `usage/ENFORCEMENT_MATRIX.md`
- `usage/ADOPTION_ENFORCEMENT_CONTRACT.md`
- `adr/ADR_0005_Kit_CI_Dogfooding.md`
- `adr/ADR_0006_Adopter_Enforcement_Contract.md`
