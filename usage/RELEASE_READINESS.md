# Release Readiness (Manifest 1.0)

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it into another repository, keep this line to preserve traceability._

Checklist for promoting `kit-manifest.yml` from experimental `0.x` to stable adoption contract **`1.0`**. See `VERSIONING.md` for version semantics.

## Release sequence

The experimental `v0.3.3` is the current source tag; it keeps manifest version `0.2` and has no GitHub Release yet. It corrects release metadata left stale in the `v0.3.2` tag. Complete one tagged adopter cycle in a real downstream project using `v0.3.3` before considering stable manifest `1.0` promotion with the checklist below. Do not treat experimental tags as stable-contract evidence or reuse the historical pre-bundle `v1.0.0` tag.

## Preconditions (all required)

- [x] **Enforcement dogfood (phase 1)** — `doc-hygiene`, `aep-advisory`, `adr-required` ([ADR-0005](../adr/ADR_0005_Kit_CI_Dogfooding.md))
- [x] **Adopter contract (phase 2)** — `usage/ADOPTION_ENFORCEMENT_CONTRACT.md`, `GOVERNANCE_WAIVERS.md`, `BOUNDARY_GATE_RECIPES.md` ([ADR-0006](../adr/ADR_0006_Adopter_Enforcement_Contract.md))
- [x] **Extended CI dogfood** — `doc-delta-advisory`, `governance-waiver-advisory`; enhanced AEP field checks; D5 **error** mode in `doc-hygiene`
- [ ] **Reference tooling adoption** — ADR-0009 permits the AEP validator; ADR-0010 adds scoped snapshot import/verification; ADR-0011 adds regression fixtures for inline boundary/ADR checks. Exercise the applicable reference tooling in the tagged `v0.3.3` adopter cycle before promotion.
- [ ] **Audit clean** — the 2026-11-30 release audit predates `v0.3.3` and does not attest to this tagged candidate. Re-run the release audit after the adopter cycle; prior audit limitations are recorded in [the audit report](AUDIT_REPORT.md).
- [ ] **Bundle stability** — bundle paths must remain stable through one tagged adopter cycle using `v0.3.3`
- [x] **Enforcement matrix** — current gate mappings distinguish policy and check execution from actual branch enforcement; `main` is not protected, consistently with the documented status.
- [x] **Navigation** — README/debugging/adopter routing retained; `ci/gate_tests/test_local_links.py` passes for tracked Markdown links. External hub-link checking was unavailable locally.
- [x] **CHANGELOG + tag** — dated notes record the pushed experimental tag `v0.3.3`; no GitHub Release has been created. Complete the downstream adopter cycle before stable promotion.

## Stable manifest 1.0 release cut steps

1. After the latest experimental tag's adopter cycle and all preconditions above, move `CHANGELOG.md` **Unreleased** entries into a dated stable version section.
2. Update `VERSIONING.md` **Current release mapping** (git tag ↔ manifest `version`).
3. Bump `kit-manifest.yml` `version` to `1.0` with explicit note if breaking vs `0.2`.
4. Tag repository (recommended: `v1.0.0-manifest` or next semver per policy).
5. Re-run audit; update `usage/AUDIT_REPORT.md`.

## Explicitly deferred past 1.0

| Item                                                        | Decision                                                                                                                                     |
| ----------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `interface/` normative promotion                            | Stay **proposal** until separate ADR                                                                                                         |
| General-purpose repository script pack / agent orchestrator | **Deferred**; ADR-0009/0010 permit scoped AEP validation and bundle import/verification; ADR-0011 adds only inline-check regression fixtures |
| Boundary gate in kit repo                                   | N/A                                                                                                                                          |
| Full AEP semantic CI parser                                 | **Deferred**; structural JSON validation + independent review                                                                                |
| Compliance certification                                    | Out of scope                                                                                                                                 |

## Related Documents

- `VERSIONING.md`
- `CHANGELOG.md`
- `usage/AUDIT_PLAYBOOK.md`
- `usage/AUDIT_REPORT.md`
- `usage/ENFORCEMENT_MATRIX.md`
- `usage/ADOPTION_ENFORCEMENT_CONTRACT.md`
- `adr/ADR_0005_Kit_CI_Dogfooding.md`
- `adr/ADR_0006_Adopter_Enforcement_Contract.md`
