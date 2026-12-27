# Evidence behind the kit

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it into another repository, keep this line to preserve traceability._

These studies inform design decisions. Their findings apply to the tasks,
hosts and checks that each study actually observed. Importing the research
bundle adds no project requirements.

## Current research priority

Use the [signed 1.0.3 release](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.3-manifest)
as a fixed baseline. Pause expansion of shared rules and internal gates while
we test four questions.

1. Does a worker finish the whole assignment on its first return without rescue?
2. Can a lower-cost model deliver more accepted work within the same limits?
3. Does guidance cause a capable model to regress, over-edit or repeat checks?
4. Does the result carry over to another host and provider without private chat state?

Start with the [rule and skill review](EXTERNAL_PROJECT_EVALUATIONS.md#rule-and-skill-evaluation-tools)
and the [evaluation method](https://github.com/rhemzal/AI_governance/blob/v1.0.3-manifest/usage/AGENT_EVALUATION.md).
The upstream contributor guide lists three steps under **Study plans and handoffs**.
AEP-020 checks whether the evaluator rejects plausible incomplete repairs.
AEP-021 varies the amount of help in 18 planned Cursor sessions with Composer 2.5.
AEP-022 reserves unseen work to compare a plain goal, an execution plan and
the same plan with Tier A. Keep answers outside worker projects. Report null
results, harms, missing evidence and costs alongside successes.

## Which tools are worth trying?

- [Compare external projects](EXTERNAL_PROJECT_EVALUATIONS.md) and [review the choices by adoption tier](EXTERNAL_PROJECT_EVALUATIONS.md#re-evaluation-tier-aware-adoption-2026-11-04).
- [Review runtime evidence](EXTERNAL_PROJECT_EVALUATIONS.md#agent-runtime-and-evidence-analysis-2026-11-04) and the [automated scenario proposal](EXTERNAL_PROJECT_EVALUATIONS.md#automated-control-scenarios-2026-11-05).
- [Read the Spec Kit and spec-gates pilot](SPEC_KIT_SPEC_GATES_PILOT.md) and [check host assumptions](POST_INCIDENT_AGENT_HOST_BOUNDARY_20261105.md).

## Did the agent finish the task?

Read the [evidence correction](POST_INCIDENT_CONTINUITY_EVIDENCE_20261212.md)
first. The original live rates were withdrawn. Inspect the
[scenario checks](experiments/agent-continuity/audit_012.py), the
[Copilot Stop probe](experiments/agent-continuity/tier_c_stop_probe.py) or the
[Harbor comparison](experiments/harbor/ablation/README.md) and its
[task instruction](experiments/harbor/ablation/instruction.spontaneous.md).

Study plans and local run records stay in the upstream repository. See the
contributor guide at the revision you are evaluating.

## Related Documents

- [Evidence for engineering methods](AI_ENGINEERING_METHODS_EVIDENCE.md)
- [Engineering playbooks](RESEARCH_ENGINEERING_PLAYBOOKS.md) and [adaptation guide](PLAYBOOK_ADAPTATION_GUIDE.md)
- [Professional standards and references](PROFESSIONAL_STANDARDS_AND_REFERENCES.md)
