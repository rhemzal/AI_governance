# ADR 0021: Governance Gate Threshold Semantics

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If copied, preserve this line._

## Status

Accepted

## Context

The A2 and A3 architecture gates define different Governance Level (G) thresholds, while their failure actions and adopter CI Maturity (CM) descriptions could be read as unconditional merge blockers. In particular, A2 is recommended at G2 and mandatory at G3, while CM2 automation is advisory. A3 is recommended at G3 and mandatory at G4, but an unqualified rule and the adopter starter required an ADR without preserving that distinction.

The kit's own `adr-required` workflow is stricter maintainer dogfood. It is not the adopter contract and does not model an adopter's declared Governance Level.

## Decision

- A2 requires a boundary contract and contract tests as a G3+ review outcome. At G2, they are recommended and missing evidence is non-blocking. CM2 CI remains advisory by default; an adopter that promotes it must change both local policy and workflow behavior.
- A3 is a warning-only recommendation at G3 and a blocking ADR requirement at G4. G0–G2 do not require a formal ADR.
- An adopter at CM3 uses the threshold-aware ADR starter and sets `GOVERNANCE_LEVEL` to the value declared in its local overlay. The check fails for an invalid level, warns without blocking at G3, and blocks at G4 when governance-impacting paths change without an added or updated numbered ADR.
- The kit's local `adr-required` workflow remains stricter maintainer dogfood. It is not copied as the adopter threshold implementation.
- Keep the gate definition, enforcement matrix, adopter contract, starter, and executable fixtures aligned with these outcomes.

Out of scope: changing other gate thresholds, making branch protection mandatory, adding an ADR scanner or external dependency, and changing the kit maintainer workflow's stricter behavior.

## Alternatives Considered

- Require an ADR for every architecture-impacting change at every Governance Level — rejected because it contradicts the stated G3 recommendation and G4 mandatory threshold.
- Make A3 advisory at all levels — rejected because it would remove the G4 mandatory control.
- Let an overlay declaration alone turn a warning into a failing status — rejected because policy text does not change workflow exit behavior.
- Change the kit's maintainer workflow to match the adopter starter — rejected because maintainers intentionally dogfood a stricter rule.

## Trade-Offs

G3 projects may proceed without a formal ADR after a warning, preserving the documented non-blocking recommendation but accepting some risk of decision rationale being recorded later. G4 remains blocking. A2 at G3 remains a required review outcome even when a CM2 status is advisory, so human review must enforce the gate unless the adopter promotes CI.

## Sensitivity Points & Risks

- A stale or incorrect `GOVERNANCE_LEVEL` can produce the wrong A3 result. The starter requires a valid explicit value and directs adopters to the local overlay; reviewers must keep them aligned.
- A3 path detection is not semantic architecture analysis. Existing path coverage and review remain necessary.
- The maintainer workflow intentionally stays stricter than the adopter starter, so its dogfood result must not be presented as the adopter's G3 behavior.
- Regression fixtures exercise G2, G3, G4, invalid configuration, and full-history ADR detection.

## Points of No Return

None. Reverting the gate text, starter, matrix, contract, tests, and this ADR restores the prior behavior; no data or external service is involved.

## Consequences

Adopter-facing A3 guidance now has explicit G thresholds and a usable G-aware example. A2 guidance distinguishes the mandatory G3 review result from advisory CM2 automation. The kit's own stricter ADR job is documented as a maintainer exception.

## Enforcement

- `ci/gate_tests/test_reference_gates.py` executes the adopter starter against G2, G3, G4, invalid-level, and ADR-presence fixtures.
- `.github/workflows/adr-required.yml` continues to require a numbered ADR for its maintainer governance-path scope.
- `usage/ENFORCEMENT_MATRIX.md` and `usage/ADOPTION_ENFORCEMENT_CONTRACT.md` publish the adopter thresholds.

## Documentation Impact

- Source of truth: `ci/ARCHITECTURE_GATES.md` and `usage/ENFORCEMENT_MATRIX.md`.
- Updated docs: `usage/ADOPTION_ENFORCEMENT_CONTRACT.md`, `usage/CI_STARTER_WORKFLOWS.md`, and this ADR.
- No documents removed or generated.

## Governance Change (If Applicable)

- Is this a governance change? Yes; A2/A3 failure semantics and adopter enforcement are clarified.
- Imported kit upgrade: none.
- Local overlay impact: none.
- Enforcement impact: the adopter A3 starter now requires a declared G level and applies warning/block behavior at the corresponding threshold.
- Migration/rollout: adopters copying section 4 set `GOVERNANCE_LEVEL` from their local overlay. Existing adopters review the A3 threshold and update the workflow if they previously enforced an unconditional ADR requirement.

## References

- `ci/ARCHITECTURE_GATES.md`
- `usage/ENFORCEMENT_MATRIX.md`
- `usage/ADOPTION_ENFORCEMENT_CONTRACT.md`
- `usage/CI_STARTER_WORKFLOWS.md` §4
- `ci/gate_tests/test_reference_gates.py`
