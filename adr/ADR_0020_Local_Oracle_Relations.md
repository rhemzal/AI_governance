# ADR 0020: Local Oracle Relations

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If copied, preserve this line._

## Status

Proposed — acceptance is the maintainer's merge decision.

## Context

The 2026-11-28 defect-seeding survey showed three gaps in checks this repository can already express. A bundle selection can be wrong without an exact expected file list. A requirement token and a behavior token can drift apart. A ledger can name a file hash that no longer matches, and two copies of the same skill can diverge, while the only record of those facts is prose.

`ci/` and `architecture/` are paths that require a numbered ADR. The checks are deterministic and use the Python standard library. They do not need a new runner, a YAML parser, or a mutation product.

## Decision

1. Lock one metamorphic relation on `ci.import_bundle.resolve_paths`: selection of `minimal` is idempotent, paths grow from `minimal` to `standard` to `full`, and the exclude list does not depend on the baseline. A `standard` bundle that omits `kit-manifest.yml` is the plant that is not monotone.
2. Add `ci.spec_token_check.cross_check` for two token lists, `ci.resume_ledger.stale_paths` for a ledger sha256 line, and `ci.skill_copies.differing_shared_paths` for bytes shared by the two skill trees.
3. Run the tests through the existing `ci/gate_tests` discovery. Add no adopter workflow, no new dependency, and no claim card.
4. Keep the 2026-11-28 verdict sentences. Record a follow-up that the checks now exist.

Out of scope: property-based generators, fuzzing, a mutation-testing tool, chaos, a repository-wide spec linter, a second YAML reader, and making the two skill trees contain the same file names.

## Alternatives Considered

- A mutation-testing tool: automated bebugging, rejected because the same survey found synthetic mutants a poor stand-in for real changes, and one planted relation is enough.
- A YAML parser, including PyYAML: rejected because `ci/import_bundle.py` reads JSON only. The relation runs on `resolve_paths` and a text lock of the manifest edges.
- A repository-wide spec linter: rejected because prose specs are not a token registry. The cross-check compares two lists the caller supplies.

## Trade-Offs

The checks make the named gaps fail in unit tests. They do not grade every spec, every ledger in the tree, or files that exist on only one side of the skill trees. A relation that is true of both a good and a bad selection would not discriminate; the plant fixture is the control for that.

## Sensitivity Points & Risks

- `current_spec_findings` treats a module that contains both result keys as the checker. A comment with those keys would look the same to that scan. The behavioral test is the discriminating control.
- `stale_paths` reads only lines of the ledger form. A different hash spelling stays quiet. When one path has several lines, the last line wins. A listed path that cannot be read is stale.
- Shared-path parity follows directory symlinks and ignores a path that is still present on only one side. An extra copy is not reported as drift. A repeated real directory stops the walk.
- The live feature ledgers are not fixtures. A stale historical hash does not fail this suite.

## Points of No Return

No service or mandatory gate is added. Deleting the three modules and their tests returns the suite to the 2026-11-28 gap. The historical verdict sentences can stay either way.

## Consequences

Maintainers gain four unit-test modules and three small standard-library functions. Adopters who copy `ci/` receive the files and do not gain a new required workflow. Constitutional rules are unchanged.

## Enforcement

`python3 -m unittest discover -s ci/gate_tests` collects the new tests through the existing doc-hygiene path. No workflow file changes. The presence scan in `ci/gate_tests/bebugging_seeds.py` is not a substitute for the plant and benign assertions.

## Documentation Impact

- Source of truth for the procedures: `usage/AI_TEST_EXECUTION_AND_DIAGNOSTICS.md`.
- Also update `usage/AI_ENGINEERING_METHODS.md`, `architecture/TERMINOLOGY_GLOSSARY.md`, `CHANGELOG.md`, and `research/EXTERNAL_PROJECT_EVALUATIONS.md`.
- No document is removed. Nothing is generated.

## Governance Change

- Is this a governance change? Yes for the ADR gate, because `ci/` and `architecture/` change. No constitutional rule changes.
- No imported-kit upgrade.
- Local overlay impact: none.
- Enforcement impact: more tests in the existing suite. No new evidence is required of adopters.
- Migration: none. Rollback is deleting the added files and the glossary and method rows.

## References

- `specs/008-relation-checks/spec.md`
- `usage/AI_TEST_EXECUTION_AND_DIAGNOSTICS.md`
- `research/EXTERNAL_PROJECT_EVALUATIONS.md` seed verdicts of 2026-11-28
