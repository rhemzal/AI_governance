# AEP-017-R1 · Targeted completeness and copy-link repair

**Autonomous Execution Plan · 26 December 2026 · READY for local repair.**
Base: `origin/main` at `806f55fe45bd5890f457b5c5d5c73436c2083473`, tree
`6f2add6dac1e9092c1e0c13332124949650e15c6`.
This plan grants no signing, tag, merge, push or GitHub Release authority.
The stable pin remains `v1.0.1-manifest`.

Independent re-audit of that main tree reproduced three release blockers:
the default Tier C checker can pass an incomplete Superpowers identity, a
failed pin checksum stays advisory, and copied bundles still contain broken
local Markdown links. The operator authorized the targeted repair only.

## Scope and verification statement

Repair the checker, add regressions against the signed v1.0.1 skill text,
treat pin integrity failure as blocking, retarget copied-tree links that
point at files absent from a selection to the public kit repository, and
extend the copied-tree link check to every Markdown file in all nine
selections. Keep `kit-manifest.yml` unchanged. Do not add experimental
installer files or maintainer scripts to a bundle.

Work stays on `fix/017-r1-tierc-completeness`. Evidence stays outside any
later tested release tree. After this branch is complete the release
decision remains **HOLD** until the repair is on `main` and re-verified.

The [v1.0.1 governed-work test input](fixtures/governed-work-v1.0.1-SKILL.txt)
is a byte-for-byte copy of the signed release’s Cursor entry. Keep it under
this plan so the historical instructions stay outside every import bundle.

## Execution declaration

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Repair the Tier C completeness checker and copied-bundle documentation links so a candidate cannot report a usable install or a clean copy while those defects remain.",
  "discovery": [
    "HIGH risk. A stable tag is a downstream dependency. Independent audit of main 806f55f showed the default checker exits 0 after only the first Superpowers path is updated, and after a tampered pinned skill fails sha256sum.",
    "Copied-tree local Markdown links remain broken in eight of nine selections. DEVELOPMENT.md in the standard copy points at .github/scripts/prepare-spec-kit-tests.sh, which the manifest does not distribute.",
    "kit-manifest.yml stays byte-identical to v1.0.1-manifest. Experimental spec_gates and maintainer scripts stay outside bundles. Upstream GitHub URLs are the existing pattern for those targets."
  ],
  "risk": "HIGH",
  "scope": {
    "paths": [
      "specs/017-stable-manifest-1-0-2/aep-r1.md",
      "specs/017-stable-manifest-1-0-2/progress.md",
      "governance/experimental/spec_gates/check-opt-in-stack.sh",
      "governance/experimental/spec_gates/OPT_IN_STACK.md",
      "ci/gate_tests/test_tier_c_profile.py",
      "ci/gate_tests/test_doc_hygiene_blocks.py",
      "specs/017-stable-manifest-1-0-2/fixtures/governed-work-v1.0.1-SKILL.txt",
      "CONTRIBUTING.md",
      "usage/HOW_TO_IMPORT.md",
      "CHANGELOG.md",
      "DEVELOPMENT.md",
      "architecture/README.md",
      "governance/README.md",
      "adr/**",
      "research/**"
    ],
    "allowed_effects": [
      "Edit the repair branch, run local tests, and write disposable copies under temporary directories."
    ],
    "approval_required": [
      "Merge, push, signing, tag creation, GitHub Release publication, real adopter projects, personal IDE profiles, or global installs."
    ]
  },
  "steps": [
    {
      "paths": [
        "ci/gate_tests/test_tier_c_profile.py",
        "specs/017-stable-manifest-1-0-2/fixtures/governed-work-v1.0.1-SKILL.txt",
        "governance/experimental/spec_gates/check-opt-in-stack.sh"
      ],
      "action": "Add failing regressions for incomplete v1.0.1 skill identity and a tampered pin checksum, then repair the checker.",
      "reason": "The current one-line fixture and first-path scan missed the audit counterexamples."
    },
    {
      "paths": [
        "ci/gate_tests/test_doc_hygiene_blocks.py",
        "DEVELOPMENT.md",
        "CHANGELOG.md",
        "architecture/README.md",
        "governance/README.md",
        "adr/**",
        "research/**"
      ],
      "action": "Add a copied-tree Markdown link regression for all nine selections, then retarget missing local links to upstream URLs.",
      "reason": "Usage-guide checks did not scan the rest of a delivered copy."
    },
    {
      "paths": [
        "CONTRIBUTING.md",
        "usage/HOW_TO_IMPORT.md",
        "governance/experimental/spec_gates/OPT_IN_STACK.md",
        "CHANGELOG.md",
        "specs/017-stable-manifest-1-0-2/progress.md"
      ],
      "action": "Index R1 from CONTRIBUTING, document pin repair and checksum failures, and keep HOLD until main is re-verified.",
      "reason": "Adopters and maintainers need the repaired completeness contract."
    }
  ],
  "verification": [
    {
      "command": "timeout 60s python3 -m unittest ci.gate_tests.test_tier_c_profile ci.gate_tests.test_doc_hygiene_blocks -v",
      "expected": "New identity, checksum and copied-tree link tests pass. Existing profile tests still pass."
    },
    {
      "command": "timeout 150s bash ci/kit_maintenance_acceptance_cmd.sh",
      "expected": "Gate suite passes with no skips."
    },
    {
      "command": "git diff --exit-code origin/main -- kit-manifest.yml",
      "expected": "The manifest contract is unchanged."
    }
  ],
  "acceptance": [
    "A real v1.0.1 governed-work file fails the default checker after only the first path, after all paths, and after paths plus version, until the commit also matches v7.1.0.",
    "For both editors a missing path, missing version, missing or short commit, or conflicting second pin fails on Tier C. A separate host commit reference leaves a valid entry usable.",
    "A tampered Superpowers file or missing checksum list makes the default Tier C checker exit 1.",
    "All nine copied selections have resolving local Markdown links.",
    "The branch is not signed, tagged, merged or published. Release decision stays HOLD pending main."
  ],
  "blocking_questions": [],
  "budget": {
    "max_repair_attempts": 3,
    "on_exhaustion": "Keep HOLD. Report the first failing check, tested tree, evidence and the next decision."
  },
  "doc_delta": "Record the completeness and copy-link repair in CHANGELOG, HOW_TO_IMPORT, OPT_IN_STACK and the AEP-017 ledger. Do not record a published pin."
}
```

## Related Documents

- [AEP-017](aep.md)
- [Candidate progress](progress.md)
- [Import pin migration](../../usage/HOW_TO_IMPORT.md)
- [Tier C completeness](../../governance/experimental/spec_gates/OPT_IN_STACK.md)
