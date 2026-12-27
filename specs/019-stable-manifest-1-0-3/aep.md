# AEP-019 · Stable manifest 1.0.3

**Autonomous Execution Plan · 27 December 2026 · READY for preparation.**

Baseline `20ae3f4cff9497f268ce1011a3102c1f3339494c` includes [AEP-018](../018-tier-c-and-release-checks/progress.md).
The [previous release](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.2-manifest)
remains at `b677f8f77f38f4acc3fa61d4ab3c188e58f3d155`.
Keep the kit's purpose, importer, integration pins, schema and defaults unchanged.

A prepared copy used to send readers to the first published row, which can be
one cut behind the signed tag. Check the actual copied text, old-pin rejection
and current matching release. Test a clean Tier C installation and an upgrade
in isolated projects. Observe a blocking gap, preserve local work and verify
recovery. No live editor or real adopter changes are required.

## Execution

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Prepare v1.0.3-manifest on main and hand the exact verified commit to the maintainer for a signed release and Wave 8.",
  "discovery": [
    "HIGH risk. Signed release contents cannot be amended. The old Tier C command could mask incomplete activation and the signed documentation could name a stale pin.",
    "AEP-018 is integrated at 20ae3f4. Reuse its copied-document checks, the installer fixtures and disposable adopters. Keep manifest 1.0 and all defaults."
  ],
  "risk": "HIGH",
  "scope": {
    "paths": [
      "CHANGELOG.md",
      "VERSIONING.md",
      "usage/RELEASE_READINESS.md",
      "usage/AUDIT_REPORT.md",
      "usage/FIX_PLAN.md",
      "CONTRIBUTING.md",
      "specs/019-stable-manifest-1-0-3/aep.md"
    ],
    "allowed_effects": [
      "Prepare, verify, push and merge the release PR on green checks. Test installs only in isolated disposable repositories.",
      "The local maintainer may sign the exact reviewed main commit and publish the verified tag after the checks below."
    ],
    "approval_required": [
      "Retargeting a release, changing defaults, rotating keys, modifying real adopters, or adding feature work."
    ]
  },
  "steps": [
    {
      "paths": [
        "CHANGELOG.md",
        "VERSIONING.md",
        "usage/RELEASE_READINESS.md"
      ],
      "action": "Cut the changelog and label the intended tag in mapping and readiness. Verify all nine selections and prepared versus published guidance.",
      "reason": "Signed bytes must be usable without guessing publication facts."
    },
    {
      "paths": [
        "usage/AUDIT_REPORT.md",
        "usage/FIX_PLAN.md",
        "CONTRIBUTING.md",
        "specs/019-stable-manifest-1-0-3/aep.md"
      ],
      "action": "Audit Waves 0–7, record evidence, compare CI and main trees, then perform the signed-tag checks and publication follow-up.",
      "reason": "Keep preparation, exact-tag verification and publication evidence distinct."
    }
  ],
  "verification": [
    {
      "command": "Run the two blocks in usage/RELEASE_READINESS.md with KIT_RELEASE_TAG=v1.0.3-manifest and repeat the rehearsal with the previous tag.",
      "expected": "Current target passes, previous target fails in the five affected selections."
    },
    {
      "command": "Run kit maintenance, the bundle upgrade matrix, isolated Tier C and the Wave 8 checks below.",
      "expected": "No open High findings. A blocking installer gap returns nonzero. The verified signed tag resolves to the reviewed commit and tree before publication."
    }
  ],
  "acceptance": [
    "Unchanged schema and defaults. The copied documents identify this cut and direct users to verify its publication.",
    "Installer success reflects completeness and preserves the reviewed snapshot on failure.",
    "The release is complete only after signed-tag Wave 8, public release verification and a dated documentation follow-up."
  ],
  "blocking_questions": [],
  "budget": {
    "max_repair_attempts": 3,
    "on_exhaustion": "Record failed evidence and hold the affected release step. Never move a tag."
  },
  "doc_delta": "Record the prepared version, upgrade steps, release audit, signing handoff and post-publication procedure."
}
```

## Local maintainer handoff

The PR identifies the tested tree. Obtain the exact merge commit and tree from
the coordinator. Never resolve a later `main` implicitly. Use a clean, detached
checkout. Check the existing signing setup locally. Keep key material, identities
and agent configuration off the record. Do not create a replacement key.

1. Fetch `origin/main` and tags. Confirm the named commit is on main, has the
   reviewed tree, and contains #115 and #116. Compare the manifest against
   `v1.0.2-manifest` and require byte equality. Confirm the previous tag
   object remains `70b993568f4e5c3785afc878e1d7e62cfad95420`.
2. Inspect local and remote tags and GitHub Releases, including drafts.
   Resume from verified state only. Stop if target, signature or release
   identity disagrees. Never replace, move or delete an existing tag.
3. Before signing, run the [two documented blocks](../../usage/RELEASE_READINESS.md#signing-required-for-stable-tags-after-v100-manifest)
   with `export KIT_RELEASE_TAG=v1.0.3-manifest`. Use mikefarah yq 4.44.3.
   Require a clean audit and green PR checks for the same tree.
4. Sign locally with the existing maintainer OpenPGP key. For a new tag use
   `git tag -s -m "AI_governance v1.0.3-manifest" v1.0.3-manifest "$COMMIT"`.
   Verify with `git tag -v v1.0.3-manifest`. Compare the expected signer locally,
   the peeled commit and the tree. Push **only** the verified tag with
   `git -c push.followTags=false push origin refs/tags/v1.0.3-manifest:refs/tags/v1.0.3-manifest`.
   Confirm the remote tag object and peeled commit. Check the annotated
   tag's GitHub verification via `gh api "repos/rhemzal/AI_governance/git/tags/$OBJECT"`.
   Require `verification.verified` before proceeding.

### Wave 8 on the exact tag

In a fresh checkout of the remote tag, compare the object, commit and tree
to the reviewed values. Set `COMMIT`, `TREE` and `OBJECT` from the independent
checks above. Run these commands in Bash from the kit root.

```bash
set -euo pipefail
export KIT_RELEASE_TAG=v1.0.3-manifest
test -z "$(git status --porcelain)"
test "$(git rev-parse "$KIT_RELEASE_TAG")" = "$OBJECT"
test "$(git rev-parse "$KIT_RELEASE_TAG^{commit}")" = "$COMMIT"
test "$(git rev-parse HEAD)" = "$COMMIT"
test "$(git rev-parse 'HEAD^{tree}')" = "$TREE"
git tag -v "$KIT_RELEASE_TAG"
git diff --exit-code v1.0.2-manifest HEAD -- kit-manifest.yml
export PYTHONDONTWRITEBYTECODE=1
timeout 150s python3 -B -m unittest -v \
  ci.gate_tests.test_local_links ci.gate_tests.test_tier_c_profile \
  ci.gate_tests.test_install_opt_in_stack \
  ci.gate_tests.test_doc_hygiene_blocks.DocHygieneBlocks.test_copied_markdown_local_links_resolve
timeout 60s python3 -I -B research/experiments/agent-continuity/tier_c_stop_probe.py
test -z "$(git status --porcelain)"
```

Repeat both release-readiness blocks on that checkout. Check the five
[playbook steps](../../usage/AUDIT_PLAYBOOK.md) against the release audit,
including the three drift controls. Require no open High, a versioned
changelog section and a matching schema-1.0 mapping. Record skips and
limits. If checks fail after push, retain the tag and hold publication.

### Publish and close

Only after a verified tag and Wave 8, publish the existing tag as stable
and Latest. For a new release, use the reviewed Markdown below as the
notes file and run
`gh release create v1.0.3-manifest --repo rhemzal/AI_governance --verify-tag --latest --title "AI_governance v1.0.3-manifest" --notes-file "$NOTES"`.
Verify the public URL, UTC `published_at`, `draft=false`, `prerelease=false`
and Latest. Recheck the tag object. Keep the release and the git tag separate.

Open a documentation-only follow-up on `main`. Date the changelog with the
UTC publication date. Change only the active mapping and readiness cut to the
[published forms](../../usage/RELEASE_READINESS.md#signing-required-for-stable-tags-after-v100-manifest)
with the exact tag URL, commit and tree. Record Wave 8, publication and limits
in `usage/AUDIT_REPORT.md` and `usage/FIX_PLAN.md`. Rehearse the published
forms with the same tag before merging on green checks. Leave signed bytes intact.

### Release notes

```markdown
## AI_governance v1.0.3-manifest

A Tier C upgrade can activate the reviewed files while leaving a tool or editor entry incomplete. The installer now returns the blocking check's exit status. An advisory profile gap alone still allows success.

- **Tier A and B.** Refresh your selected copy or pin the verified tag. Manifest 1.0, bundle names and the default standard / G2 / CM0 / Tier A setup are unchanged.
- **Tier C.** Use the [two-step upgrade](https://github.com/rhemzal/AI_governance/blob/v1.0.3-manifest/usage/FULL_OPT_IN_ADOPTION_PLAYBOOK.md). If activation already happened, keep the current files and the previous snapshot, repair the gaps and rerun the independent checker and saved acceptance command. Do not repeat the switch.
- **Copied documentation.** The prepared row identifies the signed snapshot. Confirm the published tag on GitHub. All four standard selections and full carry the versioned guidance. Minimal selections omit it.
- **Limits.** Offline Stop tests cover scripted decisions. Native editor dispatch and autonomous completion need separate evidence. The previous tag remains unchanged.

[Changes since v1.0.2-manifest](https://github.com/rhemzal/AI_governance/compare/v1.0.2-manifest...v1.0.3-manifest)
```

## Related Documents

- [Release audit](../../usage/AUDIT_REPORT.md#manifest-103-release-audit)
- [Fix plan](../../usage/FIX_PLAN.md#manifest-103)
- [Version mapping](../../VERSIONING.md#current-release-mapping)
