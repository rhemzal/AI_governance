# Release Readiness (Manifest 1.0)

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it into another repository, keep this line to preserve traceability._

Checklist for promoting `kit-manifest.yml` from experimental `0.x` to stable adoption contract **`1.0`**. See `VERSIONING.md` for version semantics.

## Release sequence

Stable manifest `1.0` was first published at [`v1.0.0-manifest`](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.0-manifest), commit `ce6abbaca58df9fa5a63291865a2e701acf3e2a7` (**unsigned** annotated tag; **do not rewrite**). For a stable import, follow the [versioning policy](../VERSIONING.md#version-scheme) and verify the tag against its GitHub Release. Downstream repository and commit identifiers are omitted from this public kit documentation. Do not treat experimental tags as stable-contract evidence or reuse the historical pre-bundle `v1.0.0` tag.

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

## Signing (required for stable tags after `v1.0.0-manifest`)

Annotated stable tags **must** carry a cryptographic signature (GPG or Sigstore)
before the matching GitHub Release is published. Verify with `git tag -v <tag>`
or the equivalent Sigstore policy check and record the method with the release.

Before signing, import the candidate selections and check the copied
`CHANGELOG.md`, `VERSIONING.md` and `usage/RELEASE_READINESS.md` against the
intended tag. `import_bundle.py --check` still verifies bytes only. Supply the
intended tag independently of the files. Check the first versioned changelog
heading after Unreleased and the first row in the [release mapping](../VERSIONING.md#current-release-mapping).
The row must name that tag once and use manifest schema `1.0`.

The last versioned cut below uses the same tag and state as the row. Its first
nonblank line is the declaration. Substitute the tag for `TAG` in these forms.

- Before signing use `(prepared)` in both places. Start the cut with
  “This snapshot identifies `TAG`. Confirm publication on GitHub Releases.”
- After publication use `(published YYYY-MM-DD)` in both places. Start with
  “The published signed pin is” followed by the linked tag in backticks, as
  in the published cut below. Both that link and the mapping's GitHub Release
  link must point to `https://github.com/rhemzal/AI_governance/releases/tag/TAG`.

Earlier cuts remain historical. The offline check compares fields. Verify the
signature and live release separately. Record the date, final commit and Latest
status only after publication.

Development checks leave the operator's tag intact. They grant no signing authority.

```bash
(
  set -euo pipefail
  m=$(mktemp)
  trap 'rm -f "$m"' EXIT
  yq -o=json '.' kit-manifest.yml > "$m"
  export KIT_MANIFEST_JSON="$m"
  env -u KIT_RELEASE_TAG timeout 60s python3 -B -m unittest discover -s ci/bundle_tests -v
  timeout 60s python3 -B -m ci.check_bundle_neutrality --source . --manifest-json "$m" --bundles full
)
```

For the pre-sign rehearsal, set `KIT_RELEASE_TAG` to the intended tag in your
shell. The command rejects an unset or empty value.

```bash
(
  set -euo pipefail
  : "${KIT_RELEASE_TAG:?KIT_RELEASE_TAG must be the intended signed tag}"
  export KIT_RELEASE_TAG
  m=$(mktemp)
  trap 'rm -f "$m"' EXIT
  yq -o=json '.' kit-manifest.yml > "$m"
  export KIT_MANIFEST_JSON="$m"
  timeout 60s python3 -B -m unittest -v ci.bundle_tests.test_import_bundle.RealManifestTests
)
```

**Historical:** `v1.0.0-manifest` is an annotated tag **without** a signature
(`git tag -v v1.0.0-manifest` → `error: no signature found`). Leave it unchanged.
Do not re-sign or move that tag.

## v1.0.1-manifest cut (published 2026-12-21)

Preconditions retained from the `v1.0.0-manifest` sequence above. Additional cut steps:

1. [x] Merge public-neutrality and license-upgrade work into the working branch
       (`fix/stop-agent-lock-skip-unverified`, including PR #99).
2. [x] Move `CHANGELOG.md` **Unreleased** entries into dated `v1.0.1-manifest`.
3. [x] Update `VERSIONING.md` / README for the follow-up cut; keep manifest
       schema `version: "1.0"`; leave `v1.0.0-manifest` untouched.
4. [x] Merge the release revision to `main` (PR #100 and PR #101), then land
       the pre-tag changelog and readiness tidy on `main`.
5. [x] Create **signed** annotated tag `v1.0.1-manifest` (`git tag -s`) at
       commit `bca99da0ee8b33d6b3c75b353beead84637d78eb`; verify with
       `git tag -v v1.0.1-manifest`.
6. [x] Publish the non-draft, non-prerelease
       [GitHub Release for `v1.0.1-manifest`](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.1-manifest).
7. [x] Record Wave 8 / release evidence in the upstream audit ledger.

**Selected snapshot sizes at the published tip:** `minimal` 16;
`standard` 139; `standard`+`architecture` 174; `full` 339.

**Signing status (2026-12-21):** `v1.0.1-manifest` is a signed annotated tag.
`git tag -v v1.0.1-manifest` reported a good maintainer signature, and GitHub
reported the tag verification as valid. Do not publish key uids, fingerprints,
or private material in kit docs. Historical `v1.0.0-manifest` remains unsigned
and unchanged.

## v1.0.2-manifest cut (published 2026-12-26)

The published signed pin is [`v1.0.2-manifest`](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.2-manifest)
at commit `b677f8f77f38f4acc3fa61d4ab3c188e58f3d155`, tree
`4c36949c3f30c76573e40b6397ac0a3a2b6f82b6`. The GitHub Release
`published_at` value is `2026-12-26T22:42:10Z`. The immutable tag keeps its
candidate-status documentation; this follow-up records the published pin
after independent verification. Previous signed pin
[`v1.0.1-manifest`](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.1-manifest)
remains at `bca99da0ee8b33d6b3c75b353beead84637d78eb`. Do not rewrite either
tag.

- [x] Manifest schema stays `1.0`. `kit-manifest.yml` is byte-identical to the previous signed pin.
- [x] Default adoption stays `standard`, G2, CM0 and Tier A.
- [x] AEP-016 repairs for snapshot activation, no-op acceptance, prerequisite checks and install reporting are recorded on the repair branch.
- [x] Clean candidate suites, nine import/update combinations, isolated Tier C install, neutrality and the release audit are recorded in `usage/AUDIT_REPORT.md`.
- [x] `CHANGELOG.md` **Unreleased** entries for this cut moved into dated `v1.0.2-manifest`.
- [x] `VERSIONING.md` maps `v1.0.2-manifest` to manifest `1.0` and the published commit.
- [x] Create **signed** annotated tag `v1.0.2-manifest` (`git tag -s`) at
      commit `b677f8f77f38f4acc3fa61d4ab3c188e58f3d155`; verify with
      `git tag -v v1.0.2-manifest`.
- [x] Publish the non-draft, non-prerelease
      [GitHub Release for `v1.0.2-manifest`](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.2-manifest).
- [x] Record Wave 8 / release evidence in the upstream audit ledger.

**Selected snapshot sizes at the published tip:** `minimal` 16;
`standard` 143; `standard`+`architecture` 178; `full` 345.

**Signing status (2026-12-26):** `v1.0.2-manifest` is a signed annotated tag.
`git tag -v v1.0.2-manifest` reported a good maintainer signature, and GitHub
reported the tag verification as valid. An independent post-release audit
confirmed the same tag object, commit, tree, publication time and Wave 8
technical checks. Do not publish key uids, fingerprints, or private material
in kit docs.

**Documentation closeout:** This `main` follow-up records the published pin.
The signed tag is not rewritten. Copies of `standard` and `full` from that
tag still contain the candidate-status changelog, version mapping and
readiness text. Minimal selections omit those three files. See A-55. After
publication, read the current pin from `main` or from a later signed tag.

**Open follow-up:** On the signed `v1.0.2-manifest` snapshot, R1-01 remains
Medium: that installer can exit 0 with an incomplete installation. The installer on
`main` now returns the completeness checker status (#115). After either installer,
run `check-opt-in-stack.sh` and `ci/run_task_acceptance_check.sh`. The signed
tag is unchanged.

Existing users of each tier:

- Tier A and B: review the `v1.0.2-manifest` changelog section. Copy adopters refresh selected files from the signed tag, then read the published pin from current `main` because the signed snapshot still contains candidate-status wording. No new default integration.
- Tier C: re-run the two-call upgrade, keep a real acceptance command, and install `cosign`, `unzip` and `jq` before a projecting install. After an upgrade from `v1.0.1-manifest`, retarget every Superpowers path, the version string and the pin commit in a preserved `governed-work` entry. After the installer, run `check-opt-in-stack.sh` and `ci/run_task_acceptance_check.sh`. Hook integrations stay experimental.

## v1.0.3-manifest cut (published 2026-12-27)

The published signed pin is [`v1.0.3-manifest`](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.3-manifest)
at commit `5659a9b33cb1498acdef5f08fe1f997083e767bc`, tree
`e9711d165f3cc6b05b1ced7f78e3aa1041d978aa`. The GitHub Release
`published_at` value is `2026-12-27T15:17:56Z`. The immutable tag keeps its
prepared-status documentation; this follow-up records the published pin
after verification. Previous signed pin
[`v1.0.2-manifest`](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.2-manifest)
remains at `b677f8f77f38f4acc3fa61d4ab3c188e58f3d155`. Do not rewrite either
tag.

- [x] Manifest schema stays `1.0`. `kit-manifest.yml` is byte-identical to the previous signed pin.
- [x] Default adoption stays `standard`, G2, CM0 and Tier A.
- [x] R1-01 installer completeness repair and A-55 copied-document checks are recorded in `usage/AUDIT_REPORT.md`.
- [x] Clean candidate suites, nine import/update combinations, isolated Tier C install, neutrality and the release audit are recorded in `usage/AUDIT_REPORT.md`.
- [x] `CHANGELOG.md` **Unreleased** entries for this cut moved into dated `v1.0.3-manifest`.
- [x] `VERSIONING.md` maps `v1.0.3-manifest` to manifest `1.0` and the published commit.
- [x] Create **signed** annotated tag `v1.0.3-manifest` (`git tag -s`) at
      commit `5659a9b33cb1498acdef5f08fe1f997083e767bc`; verify with
      `git tag -v v1.0.3-manifest`.
- [x] Publish the non-draft, non-prerelease
      [GitHub Release for `v1.0.3-manifest`](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.3-manifest).
- [x] Record Wave 8 / release evidence in the upstream audit ledger.

**Selected snapshot sizes at the published tip:** `minimal` 16;
`standard` 143; `standard`+`architecture` 178; `full` 345.

**Signing status (2026-12-27):** `v1.0.3-manifest` is a signed annotated tag.
`git tag -v v1.0.3-manifest` reported a good maintainer signature, and GitHub
reported the tag verification as valid. Wave 8 technical checks passed on
the exact signed tag. Do not publish key uids, fingerprints, or private
material in kit docs.

**Documentation closeout:** This `main` follow-up records the published pin.
The signed tag is not rewritten. Copies of `standard` and `full` from that
tag still contain the prepared changelog, version mapping and readiness
text. Minimal selections omit those three files. After publication, read
the current pin from `main` or from a later signed tag.

**Limits.** Offline Stop tests cover scripted decisions. Native editor
dispatch and autonomous completion need separate evidence. The previous
signed tag remains unchanged and still carries its historical A-55 and
R1-01 limitations.

Existing users of each tier:

- Tier A and B: review the `v1.0.3-manifest` changelog section. Copy adopters refresh selected files from the signed tag, then read the published pin from current `main` because the signed snapshot still contains prepared-status wording. No new default integration.
- Tier C: use the [two-step upgrade](FULL_OPT_IN_ADOPTION_PLAYBOOK.md) from a verified upstream checkout. If activation already happened, keep the current files and the previous snapshot, repair the gaps and rerun `check-opt-in-stack.sh` and `ci/run_task_acceptance_check.sh`. Do not repeat the switch. Hook integrations stay experimental.

## Explicitly deferred past 1.0

| Item                                                        | Decision                                                                                                                                     |
| ----------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `interface/` normative promotion                            | Stay **proposal** until separate ADR                                                                                                         |
| General-purpose repository script pack / agent orchestrator | **Deferred**; ADR-0009/0010 permit scoped AEP validation and bundle import/verification; ADR-0011 adds only inline-check regression fixtures |
| Boundary gate in kit repo                                   | N/A                                                                                                                                          |
| Full AEP semantic CI parser                                 | **Deferred**; structural JSON validation + independent review                                                                                |
| Compliance certification                                    | Out of scope                                                                                                                                 |
| Re-sign published `v1.0.0-manifest`                         | **Deferred** — leave historical unsigned tag unchanged; new cuts use signed tags                                                             |

## Related Documents

- `VERSIONING.md`
- `CHANGELOG.md`
- `usage/AUDIT_PLAYBOOK.md`
- `usage/MAINTAINER_LEDGERS.md` (pointers to upstream-only `AUDIT_REPORT.md` / `FIX_PLAN.md`)
- `usage/ENFORCEMENT_MATRIX.md`
- `usage/ADOPTION_ENFORCEMENT_CONTRACT.md`
- `adr/ADR_0005_Kit_CI_Dogfooding.md`
- `adr/ADR_0006_Adopter_Enforcement_Contract.md`
