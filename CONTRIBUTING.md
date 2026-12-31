# Contributing

## Working on this repository

- **Before a change**, read [development and checks](DEVELOPMENT.md), [agent instructions](AGENTS.md) and the [Copilot entry](.github/copilot-instructions.md).
- **For a new page**, extend a related guide first. If the topic needs its own file, follow [D5](ci/DOC_GATES.md#gate-d5--anti-fragmentation) and link it from the relevant index. Keep the front page for first visits.
- **Before a release**, use the [audit procedure](usage/AUDIT_PLAYBOOK.md), [maintainer ledgers](usage/MAINTAINER_LEDGERS.md), [release checklist](usage/RELEASE_READINESS.md) and [changelog](CHANGELOG.md).
- **For a study**, see [research and evidence limits](research/README.md) and [study plans](#study-plans-and-handoffs). For optional integrations, see the [Spec Kit preset](.specify/presets/ai-governance/README.md) and [spec-gates adapter](governance/experimental/spec_gates/README.md).

## What belongs here

This repository is a **project-agnostic** kit. Contributions should be:

- Generalizable across stacks and teams.
- Written as portable documents (mostly Markdown).
- Consistent with the repo's premise: **normative rules** live in `constitution/` and `ci/` (`ci/INTERFACE_GATES.md` for interfaces). `interface/` is proposal context, not a normative source. `architecture/rag/` is **advisory**.

## How to contribute

1. Open an issue describing the change and why it is broadly applicable.
2. Propose the smallest change that solves the problem.
3. For rule changes, update both:
   - the **normative** statement (MUST/MUST NOT), and
   - the **enforcement** expectation (how it is verified).
4. Keep documentation changes high-signal:
   - ensure referenced `.md` paths exist
   - avoid duplication (single source of truth)
   - keep the diff minimal and reviewable

## Style and consistency

- Prefer clear MUST/MUST NOT wording in normative docs.
- Avoid duplicating rules: keep a single canonical source and link to it.
- Keep filenames stable; the kit is designed to be copied into other repos.
- Avoid adding binary files or large generated artifacts; link to external references instead.

## Submitting a PR

Use the PR template and include a brief "Doc Delta" describing what changed, why, and how it should be adopted downstream.

## Preparing the next stable release

- [AEP-016 · Repair and verify installation and upgrades](specs/016-installation-integrity/aep.md) starts from the [pre-release audit](usage/AUDIT_REPORT.md#tier-c-pre-release-audit-2026-12-25).
  [Repair results and reproduction steps](specs/016-installation-integrity/progress.md).
- [AEP-017 · Verify the 1.0.2 candidate](specs/017-stable-manifest-1-0-2/aep.md) records the release procedure.
  [AEP-017-R1 · Check preserved Superpowers entries and links in copied bundles](specs/017-stable-manifest-1-0-2/aep-r1.md).
  [Publication and remaining limitations](specs/017-stable-manifest-1-0-2/progress.md#publication).
- [AEP-018 · Tier C installation results and release documentation](specs/018-tier-c-and-release-checks/aep.md) covers installer failures and version guidance in copied bundles.
  [Repair evidence](specs/018-tier-c-and-release-checks/progress.md) and [acceptance-run record](specs/018-tier-c-and-release-checks/acceptance-run-evidence.md).
- [AEP-019 · Sign and verify the 1.0.3 patch](specs/019-stable-manifest-1-0-3/aep.md) contains the maintainer handoff and release notes.

## Study plans and handoffs

These records describe experiments. A plan or an observed run does not change the defaults shipped to projects.

- **Current handoff** — [028-CAL1 · One unscored observation in Cursor](specs/028-first-return/handoff.md#028-cal1-local-handoff).
  [R3](specs/028-first-return/handoff.md#028-t2-r3-result) and [R4](specs/028-first-return/handoff.md#028-t2-r4-result) closed with zero starts.
  [The revised method](specs/028-first-return/aep.md#one-unscored-calibration) separates data protection before sending from observations during the run.
  Only explicit delegation can open the calibration. Check the [CAL1 record](specs/028-first-return/handoff.md#028-cal1-result) before acting. All nine scored starts stay on hold.
  See [026 · Component audit](specs/026-component-evidence/aep.md),
  [027 · Compact guidance results](specs/027-compact-guidance/aep.md#offline-results)
  and [028 · Offline controls](specs/028-first-return/aep.md#offline-results).
- **PR #119 outcome** — [Desktop configuration closed](specs/025-minimal-verification/progress.md#desktop-feasibility-check--2026-12-29). The check could not establish worker isolation. Both comparisons stayed unstarted. There is no open assignment on this configuration.
- **After the [1.0.3 release](usage/AUDIT_REPORT.md#signed-stable-manifest-103-release-closure--2026-12-27)** — [AEP-020 · Check the evaluator](specs/020-agent-effectiveness/aep.md) and [offline coordinator handoff](specs/020-agent-effectiveness/aep.md#local-coordinator-handoff).
- **Closed desktop window** — [AEP-021 · Review the existing Cursor Composer 2.5 records](specs/021-autonomy-calibration/aep.md) and [anonymized results](specs/021-autonomy-calibration/progress.md).
- **Deferred comparison** — [AEP-022 · Separate the plan from Tier A on unseen tasks](specs/022-guidance-comparison/aep.md). Live work needs a new decision. Current decision: DEFER.
- **Continuation and restraint** — [AEP-023 · Test continuation and restraint](specs/023-continuation-and-restraint/aep.md), [scripted controls](specs/023-continuation-and-restraint/aep.md#local-coordinator-handoff), [D4 and accept results](specs/023-continuation-and-restraint/progress.md) and [evaluator review](research/EXTERNAL_PROJECT_EVALUATIONS.md#evaluating-completion-and-restraint).
- **Closed evaluator** — [AEP-023-R1 · Original controls](specs/023-continuation-and-restraint/aep-r1.md), [AEP-023-R2 · Final repairs](specs/023-continuation-and-restraint/aep-r2.md) and [replay and limits](specs/023-continuation-and-restraint/progress.md#independent-replay-and-limits). [AEP-024 · Whole-batch status](specs/024-batch-status/aep.md) stays on hold.
- **Verification guidance** — [AEP-025 · Original design](specs/025-minimal-verification/aep.md), [T1 findings](specs/025-minimal-verification/progress.md#offline-t1-review--2026-12-29) and [paired design](specs/025-minimal-verification/aep.md#proposed-paired-outcome-screen). Archived procedures cover [T1](specs/025-minimal-verification/handoff-r2-t1.md) and [the desktop check](specs/025-minimal-verification/handoff.md).
- **Research handoffs** — [015 isolated sessions](specs/015-research-handoff/aep.md).
- **Task completion** — [013 acceptance and stopping](specs/013-task-completion/aep.md) and [one Cursor observation](research/experiments/cursor-stop/host-2026-12-16/OBSERVATION.md).
- **Autonomy** — [012-R1 evidence correction](specs/012-agent-autonomy/aep-r1.md) and [coordinator handoff](specs/012-agent-autonomy/aep-r1.md#local-coordinator-handoff). See the [original scenarios](specs/012-agent-autonomy/aep.md) and [CLI comparison limits](specs/012-agent-autonomy/aep.md#2026-12-15--authorized-composer-25-cli-comparison).
- **Copilot continuation** — [014 profile checks and Stop pilot](specs/014-copilot-continuity/aep.md), [local coordinator handoff](specs/014-copilot-continuity/aep.md#local-coordinator-handoff) and [reproducible probe](research/experiments/agent-continuity/tier_c_stop_probe.py). Compare the first stop with the actual public command output.
- **Continuity** — [011-R5 measurement plan](specs/011-agent-continuity/aep-r5.md), [R4 clean study](specs/011-agent-continuity/aep-r4.md) and [results](specs/011-agent-continuity/progress.md#011-r4--composer-clean-confirmation).
  - [R3 protocol](specs/011-agent-continuity/aep-r3.md), [handoff](specs/011-agent-continuity/aep-r3.md#local-coordinator-handoff), [model comparisons](specs/011-agent-continuity/aep-r3.md#p5--test-the-practical-model-and-one-lower-cost-alternative) and [results](specs/011-agent-continuity/progress.md#011-r3--selector-discovery).
  - [R2 batches](specs/011-agent-continuity/cursor-batch.md), [results](specs/011-agent-continuity/progress.md#cursor-batch) and [interpretation limits](specs/011-agent-continuity/progress.md#limits-of-the-report-probe).
  - [R1 plan](specs/011-agent-continuity/aep-r1.md), [offline controls](specs/011-agent-continuity/offline-controls.md) and [original study](specs/011-agent-continuity/aep.md). The original live rates were [withdrawn](research/POST_INCIDENT_CONTINUITY_EVIDENCE_20261212.md).
- **Instruction comparisons** — [010 Harbor design](specs/010-agents-ablation-harbor/aep.md) and [results](specs/010-agents-ablation-harbor/progress.md), [009 simplification plan](specs/009-governance-simplification/aep.md) and [results](specs/009-governance-simplification/progress.md).
