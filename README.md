# AI-Assisted Development Governance Kit

This repository is a reusable governance kit for **AI-assisted software development**. Its core rules and import bundles are project-agnostic; optional adoption tiers add dependencies on selected agent procedures, IDE hosts, and workflow integrations.

Normative sources live in `constitution/` and `ci/`. Advisory reasoning notes live in `architecture/rag/`.

**Version note:** The latest published source tag is stable `v1.0.0-manifest` (manifest `1.0`), released at commit `ce6abbaca58df9fa5a63291865a2e701acf3e2a7` ([GitHub Release](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.0-manifest)). This non-breaking promotion preserves the existing manifest structure, bundle names, and paths. A downstream copy adopter has now verified the stable tag's `standard` + `architecture` snapshot (170 files); see [the audit record](usage/AUDIT_REPORT.md). Historical `v1.0.0` predates the bundle manifest. See [release readiness](usage/RELEASE_READINESS.md) and [versioning](VERSIONING.md) for the release state. Pin a published tag or commit SHA. If you import from a branch ahead of the latest tag, read `CHANGELOG.md` **Unreleased** and `VERSIONING.md`.

## I am…

- **Kit maintainer** — [DEVELOPMENT.md](DEVELOPMENT.md), [Audit playbook](usage/AUDIT_PLAYBOOK.md), kit CI workflows (`.github/workflows/`), [Release readiness](usage/RELEASE_READINESS.md)
- **Adopter** — [Adoption bundles](usage/ADOPTION_BUNDLES.md), [Enforcement contract](usage/ADOPTION_ENFORCEMENT_CONTRACT.md), [How to import](usage/HOW_TO_IMPORT.md), [**Scope & hosts (adoption tiers)**](usage/ADOPTION_SCOPE_AND_HOSTS.md), [**Full opt-in playbook**](usage/FULL_OPT_IN_ADOPTION_PLAYBOOK.md) (humans + agents), [Existing project](usage/FOR_EXISTING_PROJECTS.md), [QUICKGUIDE](usage/QUICKGUIDE.md) Recipes D/E
- **AI agent** — [AGENTS.md](AGENTS.md), [QUICKGUIDE](usage/QUICKGUIDE.md) Recipes A/B, [Enforcement matrix](usage/ENFORCEMENT_MATRIX.md)

## First choices (pick these before installing more)

These four scales are separate. Default for a serious solo AI-assisted project:

**`standard` + Governance Level G2 + CI Maturity CM0 + adoption tier A.**

| Scale                        | What you choose                                        | Default                                                     | Detail                                                         |
| ---------------------------- | ------------------------------------------------------ | ----------------------------------------------------------- | -------------------------------------------------------------- |
| **Bundle**                   | How much kit documentation to import                   | `standard` (`minimal` for a one-week trial)                 | [Adoption bundles](usage/ADOPTION_BUNDLES.md)                  |
| **Governance Level (G0–G4)** | How much process the **project** needs                 | **G2** for serious solo / multi-agent work                  | [Adaptive governance](constitution/ADAPTIVE_GOVERNANCE.md)     |
| **CI Maturity (CM0–CM3)**    | Which **CI/review gates** to wire now                  | **CM0** first; raise when prerequisites exist               | [Enforcement contract](usage/ADOPTION_ENFORCEMENT_CONTRACT.md) |
| **Adoption tier (A/B/C)**    | Snapshot only vs procedures vs experimental host stack | **A**; B/C only with a verified host path and authorization | [Scope & hosts](usage/ADOPTION_SCOPE_AND_HOSTS.md)             |

Assessment (Recipes D/E) ends with a **tier A** recommendation unless the operator already authorized tier B or C. Do not install the experimental stack from an assessment alone.

### Other AI agents / IDEs

Cursor and VS Code + GitHub Copilot have documented instruction routes. For any other agent or harness:

1. Keep one project policy: host `AGENTS.md` plus `governance/LOCAL_OVERLAY.md`.
2. Merge a short pointer into that harness's native instruction file (for example `CLAUDE.md`, a custom system prompt, or the tool's project rules). Do not replace host instructions with a kit file.
3. Stay on **tier A** until a fresh session proves that the harness discovers and follows that entry. Do not install tier B procedures or tier C Stop/workflow adapters by guessing paths.

See [IDE adapters](usage/ADOPTION_SCOPE_AND_HOSTS.md#ide-adapters) and [Other agents](usage/ADOPTION_SCOPE_AND_HOSTS.md#other-agents).

## Choose your path (evaluate / import / extend)

- **Evaluate in 10 minutes**: read the assessment prompt in [Quick use](#quick-use-existing-project), then skim [Core rules](constitution/AI_RULES.md), [Daily AI work](constitution/AI_ENFORCEMENT_DAILY.md), and [Adaptive governance](constitution/ADAPTIVE_GOVERNANCE.md).
- **Import minimal useful subset**: pick a bundle in [kit-manifest.yml](kit-manifest.yml) ([human guide](usage/ADOPTION_BUNDLES.md): `minimal` or `standard`), then follow [How to Import](usage/HOW_TO_IMPORT.md) and [CI minimum adoption](usage/CI_MINIMUM_ADOPTION.md). Agent projections: [AGENTS.md](AGENTS.md), [.github/copilot-instructions.md](.github/copilot-instructions.md).
- **Extend/customize the kit**: use [Local overlays & precedence](usage/LOCAL_OVERLAY_AND_PRECEDENCE.md), [ADR template](adr/ADR_TEMPLATE.md), and [Architecture decision framework](architecture/ARCHITECTURE_DECISION_FRAMEWORK.md) before changing canonical rules.

## Safe adoption

Copy the selected snapshot into a fresh `vendor/AI_governance/` directory and merge a short host instruction entry point. Preserve project-owned agent instructions, changelog, development commands and version policy. The scoped importer refuses existing destinations and verifies the selected bundle against its source; optional bundles are not silently required. See [import procedure](usage/HOW_TO_IMPORT.md) and [ADR-0010](adr/ADR_0010_Safe_Bundle_Import.md).

## Adoption tiers

- **A — Project-agnostic governance baseline:** import a chosen kit bundle and merge host guidance; no project-local spec-gates runtime.
- **B — IDE-routed agent procedures:** add the pinned procedure library and route its skill through each selected IDE; no spec-gates or Stop hook by itself.
- **C — Host-integrated verification workflow:** with explicit authorization, add experimental spec-gates, host-specific Stop adapters, workflow integration, and a real adopter acceptance command. Verify native dispatch separately for each host.

See [adoption scope, authorization, and hosts](usage/ADOPTION_SCOPE_AND_HOSTS.md) for the full comparison and requirements.

## Bounded agent execution

The task mandate defines the outcome, allowed targets/effects, and separate approvals. Agents refine plans and repair verification failures within that mandate and a declared budget. Technical risk determines verification depth; it does not automatically require repeated approval for authorized preparation. Completion evidence identifies the tested revisions and environment; long-running work preserves compact state for resume or handoff.

- Canonical contract: [AI_ENFORCEMENT](constitution/AI_ENFORCEMENT.md) §§1.1–1.4
- Structured PR plans and migration: [AEP validation](usage/AEP_VALIDATION.md)
- Results and handoff: [AI run evidence](usage/AI_RUN_EVIDENCE.md)
- Gate correctness and copyable regression coverage: [ADR-0011](adr/ADR_0011_Gate_Input_Validation.md)
- Decisions: [ADR-0008](adr/ADR_0008_Bounded_Agent_Execution.md), [ADR-0009](adr/ADR_0009_Structured_AEP_Validation.md)

The AEP checker validates declaration shape; authority, feasibility, and actual results remain separate review/control responsibilities. The kit provides a small reference validator, not an agent orchestration platform.

## Adopting engineering methods in an existing project

[Engineering Methods Adoption](usage/ENGINEERING_METHODS_ADOPTION.md) provides a pinned-upgrade
and one-slice pilot path. The [evidence review](research/AI_ENGINEERING_METHODS_EVIDENCE.md)
distinguishes empirical findings, vendor case studies and kit design choices. AI_RULES §6.5
requires a proportionate method/verification rationale in existing task evidence; it mandates
no specific AI tool or new CI gate. Minimal includes the selector and rollout guide.

For selected legacy invariants, the optional `ci/ratchet_findings.py` rejects new finding
identities while reporting inherited debt. It requires successful comparable host scans;
importing it does not activate enforcement. [ADR-0012](adr/ADR_0012_Outcome_Based_Method_Adoption.md)
records the trade-offs and rollout boundary.

## Grounded in engineering practice

This project does not attempt to reinvent software engineering fundamentals.
It adapts proven engineering playbook principles for AI-assisted development.

The goal is not enterprise bureaucracy, but lightweight, adaptive governance suitable for solo developers, teams, and AI coding agents.

The kit draws on established practices — including code health, playbook-driven shared practice, repository-local AI instructions, AI-assisted development harnesses, adaptive CI/CD, delivery metrics, security automation, and operational excellence — without copying enterprise processes directly.

Research and adaptation references (non-normative): [research/RESEARCH_ENGINEERING_PLAYBOOKS.md](research/RESEARCH_ENGINEERING_PLAYBOOKS.md), [research/PLAYBOOK_ADAPTATION_GUIDE.md](research/PLAYBOOK_ADAPTATION_GUIDE.md).

## Quick use (existing project)

If you’re evaluating this kit for an existing repo, start with an assessment prompt before importing anything.

- For ready-to-use prompt recipes, see `usage/QUICKGUIDE.md` (Recipe D/E).

### Copy-paste prompt (URL reference → adoption recommendation)

```
This task is assessment-only. Do not change code/docs.

Context:
- I want to evaluate adopting the AI_governance kit: https://github.com/rhemzal/AI_governance
- My repo may be new or already in progress.

1) Summarize what this kit provides (rules, enforcement, workflows) and what it does NOT provide.
2) Assess what parts are applicable to my repo right now and what to defer.
3) Recommend four choices separately: bundle, Governance Level (G), CI Maturity (CM0 → CM3), and adoption tier (A/B/C). Default unless justified otherwise: standard + G2 + CM0 + tier A.
4) Recommend an import approach (Copy vs Submodule vs Fork) and the minimal set of folders to import first.

Output:
- A short assessment.
- The four choices with prerequisites (bundle, G, CM, tier).
- What to defer (and why). Assessment ends at tier A unless I already authorized tier B or C; do not install the experimental stack from this assessment.
- Max 3 blocking questions (only if truly necessary).
```

## What changes after adoption (expected AI behavior)

If you actually adopt the kit (import + follow the workflows), you should expect the assistant to:

- consult repo sources of truth first (rules/docs/tests/ADRs) before asking basic questions
- keep scope explicit and diffs small
- escalate to high-risk mode for boundary and contract changes: a compliance report, and an ADR when `constitution/AI_RULES.md` (Architecture Selection) and Gate A3 require one
- treat CI adoption progressively (high-signal checks first, stricter gates when prerequisites exist)
- keep documentation aligned with behavior (using `DOC DELTA` as PR evidence/metadata)
- treat `notes/**` as non-canonical working notes (do not rewrite unless explicitly instructed)

## Start here (top links)

- Core rules: [constitution/AI_RULES.md](constitution/AI_RULES.md)
- Daily AI work: [constitution/AI_ENFORCEMENT_DAILY.md](constitution/AI_ENFORCEMENT_DAILY.md)
- High-risk changes: [constitution/AI_ENFORCEMENT.md](constitution/AI_ENFORCEMENT.md)
- Import bundles (machine-readable): [kit-manifest.yml](kit-manifest.yml)
- Adoption bundles (human guide): [usage/ADOPTION_BUNDLES.md](usage/ADOPTION_BUNDLES.md)
- Kit versioning policy: [VERSIONING.md](VERSIONING.md)
- Doc hygiene review: [PROACTIVE_TRIGGER_MAP.md](usage/PROACTIVE_TRIGGER_MAP.md), [DOC_GATES.md](ci/DOC_GATES.md)
- Import guidance: [usage/HOW_TO_IMPORT.md](usage/HOW_TO_IMPORT.md)
- Quick recipes & prompts: [usage/QUICKGUIDE.md](usage/QUICKGUIDE.md)
- Testing quickstart: [DEVELOPMENT.md](DEVELOPMENT.md)
- AI engineering methods (harness, runtime interaction, specs, parallelism, evals): [usage/AI_ENGINEERING_METHODS.md](usage/AI_ENGINEERING_METHODS.md) — focused guides: [AGENT_HARNESS_ENGINEERING.md](usage/AGENT_HARNESS_ENGINEERING.md), [AGENT_RUNTIME_INTERACTION.md](usage/AGENT_RUNTIME_INTERACTION.md), [SPEC_DRIVEN_AI_DEVELOPMENT.md](usage/SPEC_DRIVEN_AI_DEVELOPMENT.md), [AGENT_PARALLEL_EXECUTION.md](usage/AGENT_PARALLEL_EXECUTION.md), [AGENT_EVALUATION.md](usage/AGENT_EVALUATION.md)
- Claim cards for absorbed theses: `ci/claim_cards.json`, rules in [usage/AGENT_EVALUATION.md](usage/AGENT_EVALUATION.md), decision in [adr/ADR_0014_Claim_Card_Registry.md](adr/ADR_0014_Claim_Card_Registry.md)
- AI test diagnostics playbook: [usage/AI_TEST_EXECUTION_AND_DIAGNOSTICS.md](usage/AI_TEST_EXECUTION_AND_DIAGNOSTICS.md)
- Debugging index (start here): [usage/DEBUGGING_INDEX.md](usage/DEBUGGING_INDEX.md)
- Debugging effectiveness catalog: [usage/DEBUGGING_EFFECTIVENESS_CATALOG.md](usage/DEBUGGING_EFFECTIVENESS_CATALOG.md)
- Debugging acceleration playbook: [usage/DEBUGGING_ACCELERATION_PLAYBOOK.md](usage/DEBUGGING_ACCELERATION_PLAYBOOK.md)
- Debugging decision prompts: [usage/DECISION_PROMPTS_DEBUGGING.md](usage/DECISION_PROMPTS_DEBUGGING.md)
- Progressive CI adoption: [usage/CI_MINIMUM_ADOPTION.md](usage/CI_MINIMUM_ADOPTION.md)
- Enforcement matrix (what CI automates): [usage/ENFORCEMENT_MATRIX.md](usage/ENFORCEMENT_MATRIX.md)
- Adoption enforcement contract: [usage/ADOPTION_ENFORCEMENT_CONTRACT.md](usage/ADOPTION_ENFORCEMENT_CONTRACT.md)
- Governance waivers: [usage/GOVERNANCE_WAIVERS.md](usage/GOVERNANCE_WAIVERS.md)
- Boundary gate recipes: [usage/BOUNDARY_GATE_RECIPES.md](usage/BOUNDARY_GATE_RECIPES.md)
- CI starter workflows (reference): [usage/CI_STARTER_WORKFLOWS.md](usage/CI_STARTER_WORKFLOWS.md) (kit repo: `.github/workflows/doc-hygiene.yml`, `aep-advisory.yml`, `adr-required.yml`)
- AEP validation spec: [usage/AEP_VALIDATION.md](usage/AEP_VALIDATION.md)
- Security minimum adoption: [usage/SECURITY_MINIMUM_ADOPTION.md](usage/SECURITY_MINIMUM_ADOPTION.md)
- Governance KPI scorecard: [usage/GOVERNANCE_SCORECARD.md](usage/GOVERNANCE_SCORECARD.md)
- Audit playbook (kit review): [usage/AUDIT_PLAYBOOK.md](usage/AUDIT_PLAYBOOK.md)
- AI run evidence block: [usage/AI_RUN_EVIDENCE.md](usage/AI_RUN_EVIDENCE.md)
- Proactive trigger map (multi-agent): [usage/PROACTIVE_TRIGGER_MAP.md](usage/PROACTIVE_TRIGGER_MAP.md)
- Agent instruction projection: [AGENTS.md](AGENTS.md)
- Copilot instruction projection: [.github/copilot-instructions.md](.github/copilot-instructions.md)
- Translation freshness guidance: [usage/TRANSLATION_FRESHNESS.md](usage/TRANSLATION_FRESHNESS.md)
- Architecture guidance (start here): [architecture/README.md](architecture/README.md)
- Architecture decision framework: [architecture/ARCHITECTURE_DECISION_FRAMEWORK.md](architecture/ARCHITECTURE_DECISION_FRAMEWORK.md)
- Architecture decision prompt (copy-paste): [architecture/ARCHITECTURE_DECISION_PROMPT.md](architecture/ARCHITECTURE_DECISION_PROMPT.md)
- Solution class taxonomy & coverage: [architecture/SOLUTION_CLASS_TAXONOMY.md](architecture/SOLUTION_CLASS_TAXONOMY.md)
- ADR template: [adr/ADR_TEMPLATE.md](adr/ADR_TEMPLATE.md)
- ADR index: [adr/README.md](adr/README.md)
- Local overlays & precedence: [usage/LOCAL_OVERLAY_AND_PRECEDENCE.md](usage/LOCAL_OVERLAY_AND_PRECEDENCE.md)
- External project evaluations: [research/EXTERNAL_PROJECT_EVALUATIONS.md](research/EXTERNAL_PROJECT_EVALUATIONS.md)
- [Which tools can test whether agent instructions help?](research/EXTERNAL_PROJECT_EVALUATIONS.md#rule-and-skill-evaluation-tools) compares existing tools, replays public data and checks how they grade an incomplete repair.
- Current adoption assessment: [Tier-aware reassessment](research/EXTERNAL_PROJECT_EVALUATIONS.md#re-evaluation-tier-aware-adoption-2026-11-04) — selected upgrades, measurable optional pilots and overengineering limits
- Runtime assessment and implementation record: [Agent runtime and evidence analysis](research/EXTERNAL_PROJECT_EVALUATIONS.md#agent-runtime-and-evidence-analysis-2026-11-04) — actual execution and remaining evidence limits
- Automated scenario evaluation proposal: [Runner comparison and local handoff](research/EXTERNAL_PROJECT_EVALUATIONS.md#automated-control-scenarios-2026-11-05) — bounded Harbor pilot, independent grading and qualification limits
- [Plan 009 · Which governance instructions help an agent finish?](specs/009-governance-simplification/aep.md) ([progress](specs/009-governance-simplification/progress.md)) compares short and current instructions with the same tools, permissions and outcome checks.
- [Plan 010 · Discriminative Harbor matrix for AGENTS ablation](specs/010-agents-ablation-harbor/aep.md) ([progress](specs/010-agents-ablation-harbor/progress.md)) qualifies tasks the bare host fails, then ablates AGENTS arms via existing Harbor jobs—no new runner, no default change during the study. Maintainer Harbor notes: [ablation README](research/experiments/harbor/ablation/README.md) and [spontaneous C1 instruction](research/experiments/harbor/ablation/instruction.spontaneous.md).
- [012-R1 · Correct the evidence for autonomous completion](specs/012-agent-autonomy/aep-r1.md) · [current local handoff for both plans](specs/012-agent-autonomy/aep-r1.md#local-coordinator-handoff) · [17 independent checks](research/experiments/agent-continuity/audit_012.py)
- [013 · Check all authorized work before stopping](specs/013-task-completion/aep.md) uses the same local acceptance command directly and through the experimental Cursor Stop adapter in a disposable project. Post-merge live trial note: [cursor-stop host 2026-12-16](research/experiments/cursor-stop/host-2026-12-16/OBSERVATION.md).
- [012 · Original autonomy scenarios](specs/012-agent-autonomy/aep.md) · [Composer CLI results and limits](specs/012-agent-autonomy/aep.md#2026-12-15--authorized-composer-25-cli-comparison) · [011-R5 · Original measurement plan](specs/011-agent-continuity/aep-r5.md)
- [011-R4 · Closed Composer clean selector study](specs/011-agent-continuity/aep-r4.md) · [R4 results and limits](specs/011-agent-continuity/progress.md#011-r4--composer-clean-confirmation) · [R3 results](specs/011-agent-continuity/progress.md#011-r3--selector-discovery)
- [011-R3 · Verify repairs and correct stops in Cursor](specs/011-agent-continuity/aep-r3.md) · [local coordinator handoff](specs/011-agent-continuity/aep-r3.md#local-coordinator-handoff) · [separate Composer 2.5 and cost comparisons](specs/011-agent-continuity/aep-r3.md#p5--test-the-practical-model-and-one-lower-cost-alternative) · [R2 interpretation limits](specs/011-agent-continuity/progress.md#limits-of-the-report-probe)
- [011-R2 · Synthetic release batches in Cursor](specs/011-agent-continuity/cursor-batch.md) · [results](specs/011-agent-continuity/progress.md#cursor-batch) · [R1 measurement plan](specs/011-agent-continuity/aep-r1.md) · [offline controls](specs/011-agent-continuity/offline-controls.md) · [incident review](research/POST_INCIDENT_CONTINUITY_EVIDENCE_20261212.md) · [original protocol](specs/011-agent-continuity/aep.md). The original live rates are withdrawn.
- Spec Kit + spec-gates pilot and local handoff: [research/SPEC_KIT_SPEC_GATES_PILOT.md](research/SPEC_KIT_SPEC_GATES_PILOT.md)
- In-repo Spec Kit profile and pinned work procedures: [.specify/presets/ai-governance/README.md](.specify/presets/ai-governance/README.md)
- Experimental spec-gates adapter (opt-in): [governance/experimental/spec_gates/README.md](governance/experimental/spec_gates/README.md)
- Engineering playbook research: [research/RESEARCH_ENGINEERING_PLAYBOOKS.md](research/RESEARCH_ENGINEERING_PLAYBOOKS.md)
- Playbook adaptation guide: [research/PLAYBOOK_ADAPTATION_GUIDE.md](research/PLAYBOOK_ADAPTATION_GUIDE.md)

## Repository structure

- `constitution/` — core rules and enforcement contracts
- `ci/` — CI gate principles (implementation varies by stack)
- `adr/` — ADR templates and accepted decisions for this kit
- `usage/` — import and adoption workflows (including prompt recipes)
- `notes/` — committed vs local parking-lot notes
- `architecture/` — [decision guidance entry point](architecture/README.md) (framework, prompt, taxonomy, data modeling)
- `architecture/rag/` — advisory theory notes (use `rag/RAG_NOTE_TEMPLATE.md` for new notes)
- `research/` — advisory research notes, engineering playbook research, professional standards references, and external project evaluations

## PR Habit: “Doc Delta”

When a PR changes behavior, include the `### DOC DELTA` block from [usage/HOW_TO_USE_WITH_COPILOT.md](usage/HOW_TO_USE_WITH_COPILOT.md).

`DOC DELTA` is PR evidence/metadata: reference the source of truth (code/tests/ADRs) and list which docs were updated/removed.

## Attribution / Traceability

If you copy parts of this kit into another repository, preserve the “Provenance” banner at the top of imported documents so the origin remains traceable.

## Disclaimer

This repository provides governance guidance and reusable documentation. It is not legal advice and does not guarantee compliance with any standard or regulation.

## License

This repository is intended to be publishable and reusable.

- Documentation and other non-code content: **CC BY 4.0** (see `LICENSE`).
- Code (if any): **MIT** (see `LICENSE-CODE`).

## Contributing

See `CONTRIBUTING.md`.

## Security

See `SECURITY.md`.
