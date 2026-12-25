# Using the kit

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it into another repository, keep this line to preserve traceability._

Keep the same working agreement when you switch coding assistants. The
portable rules live in the repository. You choose how each editor reads them
and which checks run automatically.

- **New here?** [Try a read-only review](QUICKGUIDE.md#try-it-on-a-recent-change) on a change you know.
- **An agent stopped early?** [Compare the result with the original request](AI_RUN_EVIDENCE.md#minimal-evidence-block-copypaste) and give the next session the remaining check.
- **Changing tools?** [Connect another editor](ADOPTION_SCOPE_AND_HOSTS.md#ide-adapters) to the same policy and verify discovery in a fresh session.

## Start or update an adoption

- **Considering the kit?** [Assess your project](QUICKGUIDE.md#recipe-e--adoption-assessment-existing-repo-kit-not-yet-imported--url-reference) without changing files.
- **Ready to copy?** [Choose a bundle](ADOPTION_BUNDLES.md#quick-picker), then [import and verify it](HOW_TO_IMPORT.md#option-a-copy-into-a-fresh-kit-directory).
- **Already using it?** [Review the existing project](FOR_EXISTING_PROJECTS.md), [check what changes on disk](ADOPTION_REPO_FOOTPRINT.md) or [update a copy](HOW_TO_IMPORT.md#re-adoption).
- **Project rules differ?** Set [local precedence](LOCAL_OVERLAY_AND_PRECEDENCE.md) and choose [how much process you need](../constitution/ADAPTIVE_GOVERNANCE.md).
- **Adding IDE integrations?** Check [scope and permissions](ADOPTION_SCOPE_AND_HOSTS.md) before the [optional installation](FULL_OPT_IN_ADOPTION_PLAYBOOK.md).

## Give an agent a task

- Start with [daily instructions](../constitution/AI_ENFORCEMENT_DAILY.md) or the [high-risk procedure](../constitution/AI_ENFORCEMENT.md). Use the [trigger map](PROACTIVE_TRIGGER_MAP.md) to decide what to read.
- For multi-step work, [define the plan](AEP_VALIDATION.md) and [record the result](AI_RUN_EVIDENCE.md).
- For a failed test, start with [diagnostics](AI_TEST_EXECUTION_AND_DIAGNOSTICS.md). If the cause is unclear, use the [debugging index](DEBUGGING_INDEX.md) or the [debugging playbook](DEBUGGING_ACCELERATION_PLAYBOOK.md).
- For editor setup, follow the [Copilot guide](HOW_TO_USE_WITH_COPILOT.md) or [VS Code guide](HOW_TO_USE_WITH_VSCODE.md).

## Improve how you work

[Pick an engineering method](AI_ENGINEERING_METHODS.md) and [try it on one change](ENGINEERING_METHODS_ADOPTION.md).
Consult only the guide for the problem at hand.

- [Tools and environment](AGENT_HARNESS_ENGINEERING.md) or [interaction at runtime](AGENT_RUNTIME_INTERACTION.md)
- [Development from a spec](SPEC_DRIVEN_AI_DEVELOPMENT.md) or [independent parallel tasks](AGENT_PARALLEL_EXECUTION.md)
- [Evaluate agent results](AGENT_EVALUATION.md) or [measure governance costs and benefits](GOVERNANCE_SCORECARD.md)

## Related Documents

- [CI checks and automation](../ci/README.md)
- [Decision record template](../adr/ADR_TEMPLATE.md)
- [Kit manifest](../kit-manifest.yml)
- [Translation maintenance](TRANSLATION_FRESHNESS.md)
