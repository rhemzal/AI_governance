# Evidence behind the kit

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it into another repository, keep this line to preserve traceability._

These studies inform design decisions. Their findings apply to the tasks,
hosts and checks that each study actually observed. Importing the research
bundle adds no project requirements.

## Current research priority

The 2026-12-29 component audit separates useful checks, overhead and open
questions. See the [upstream study handoff](https://github.com/rhemzal/AI_governance/blob/main/CONTRIBUTING.md#study-plans-and-handoffs)
for 026–028. The [C1 comparison](experiments/harbor/ablation/README.md)
now checks assigned inputs separately. The original overlay effect remains
uncertain. Study plans stay upstream.

Use the [signed 1.0.3 release](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.3-manifest)
as a fixed baseline. Pause expansion of shared rules and internal gates while
we test four questions.

1. Does a worker finish the whole assignment on its first return without rescue?
2. Can a lower-cost model deliver more accepted work within the same limits?
3. Does guidance cause a capable model to regress, over-edit or repeat checks?
4. Does the result carry over to another host and provider without private chat state?

Start with the [rule and skill review](EXTERNAL_PROJECT_EVALUATIONS.md#rule-and-skill-evaluation-tools)
and the [evaluation method](https://github.com/rhemzal/AI_governance/blob/v1.0.3-manifest/usage/AGENT_EVALUATION.md).
The [evaluator review](EXTERNAL_PROJECT_EVALUATIONS.md#evaluating-completion-and-restraint)
explains the next decisions. Find the plans in the upstream contributor guide.

- **020** checks the grader against known faults. Keep the extra probes separate.
- **021** records the closed Cursor Composer 2.5 screen in the upstream
  contributor guide. All 18 attempts passed the original functional grader.
  The series has no Tier A arm. Even the least guided tasks requested
  verification. Both interfaces were checked on 6/6, 6/6 and 2/6 attempts
  as instructions became less specific. No continuation opportunity arose.
- **023** separates file outcomes from decisions. Both selected D4 reports
  misstated which projects were present. Neither start qualifies for a rate.
- **023-R1** passed its original offline tests. Additional checks found
  that merely listing directories could change a decision. **023-R2**
  corrected that decision. Its final repair passed 29 focused tests.
  The helper still accepts some malformed host evidence. Its repair
  budget is spent. Development is closed. Keep the helper for replay only.
- **025** prepared a private comparison of no verification cue, one
  reminder and a recipe independently of the batch experiment.
  In one directed trial the report compared all six post-edit results.
  The desktop check could not establish worker isolation. The study
  closed this configuration with all nine scored slots unused. The
  six-slot alternative also stayed unstarted. See the contributor guide
  for the decision and archived procedures.
- **024** waits for evaluator qualification, isolation and attribution before comparing queue
  feedback, whole-batch status and a cue to check the workspace again.
  Both 024 and 025 require separate approval for live work.
- **022** reserves unseen tasks for a later comparison of a goal, a plan and
  the plan with Tier A. Current decision: DEFER. Live trials require a
  separate decision.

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
