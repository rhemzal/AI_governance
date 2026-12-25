# Choosing checks for a project

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it into another repository, keep this line to preserve traceability._

Copying the kit leaves your project’s CI configuration in your hands.
[Start with the minimum](../usage/CI_MINIMUM_ADOPTION.md) and check the
[enforcement matrix](../usage/ENFORCEMENT_MATRIX.md) before relying on a check.

## What could go wrong?

- **A change breaks a boundary.** Choose an [architecture check](ARCHITECTURE_GATES.md) and a [boundary test](../usage/BOUNDARY_GATE_RECIPES.md).
- **An interface changes.** Review the [interface contract](INTERFACE_GATES.md).
- **The agent reports success.** Compare [test requirements](TEST_GATES.md) with the [run evidence](../usage/AI_RUN_EVIDENCE.md). A valid report alone cannot prove a test ran.
- **Documentation drifts.** Use the [documentation checks](DOC_GATES.md) for links, ownership and new topics.
- **A check needs an exception.** Follow the [waiver process](../usage/GOVERNANCE_WAIVERS.md).

## Related Documents

- [Decide which checks apply](../usage/ADOPTION_ENFORCEMENT_CONTRACT.md)
- [Adapt a workflow](../usage/CI_STARTER_WORKFLOWS.md)
- [Set a security baseline](../usage/SECURITY_MINIMUM_ADOPTION.md)
- [Review the kit’s recorded claims](claim_cards.json)
