# Adopting This Kit in Existing Projects

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it into another repository, keep this line to preserve traceability._

Use the current import path. Do not copy `constitution/` into the project root and do not turn on CI gates as part of copying files.

An earlier draft of this page told adopters to add `constitution/` and optional warning gates first. That conflicted with the snapshot importer and the adoption contract.

## Where rules live

| Location                                                                           | Role                                                     |
| ---------------------------------------------------------------------------------- | -------------------------------------------------------- |
| Host `AGENTS.md`, `.github/copilot-instructions.md`, `governance/LOCAL_OVERLAY.md` | Project authority. Read these first.                     |
| Kit snapshot (`vendor/AI_governance/` or your recorded root layout)                | Imported baseline. Paths in kit documents resolve there. |
| `notes/local/**`                                                                   | Optional human notes; not a second policy tree.          |

Do not run with two sources of truth. Record baseline vs reference-only in an ADR ([How to import](HOW_TO_IMPORT.md#if-you-already-have-governance)).

## Agent context (each task)

1. **Mandate** — Use the host entry point and overlay before loading kit `constitution/` files. The kit projection in `AGENTS.md` does not replace host instructions.
2. **Local conventions** — In `governance/LOCAL_OVERLAY.md`, load only the **Local constraints** rows whose **Load when** column matches the files you will edit. Do not load the other rows. If no row matches and the module is unfamiliar, run at most one discovery pass on that module ([Discover local constraints](ENGINEERING_METHODS_ADOPTION.md#discover-local-constraints)). Write at most three rows; do not add an `agent-os/standards/` tree.
3. **Corpus budget** — Use [Proactive trigger map](PROACTIVE_TRIGGER_MAP.md) before bulk-reading `architecture/` or `research/`. Import and overlay docs beat optional corpora for adoption work.
4. **Requirement changes** — Pick one path for a given change: Spec Kit profile, OpenSpec delta, or a direct edit with existing checks. Do not give the same change both a `specs/<feature>/` tree and an OpenSpec change ([Choosing a requirement path](SPEC_DRIVEN_AI_DEVELOPMENT.md#choosing-a-requirement-path)).

Pinned Superpowers procedures and the project Spec Kit preset are **not** in import bundles. Copy them only from [How to import](HOW_TO_IMPORT.md#opt-in-work-procedures) when you want governed-work routing; that copy does not install spec-gates or a Stop hook.

## Maintainer sequence

1. **Snapshot** — [How to import](HOW_TO_IMPORT.md) Option A (or submodule/fork). Use `--readopt` for an already-imported tree; do not delete `vendor/AI_governance` to force a first import again.
2. **Entry points** — Merge the governance baseline block into existing `AGENTS.md` and add a short route to each IDE's native instruction file (for example `.github/copilot-instructions.md` for VS Code + GitHub Copilot); do not replace host files. See [IDE adapters](ADOPTION_SCOPE_AND_HOSTS.md#ide-adapters).
3. **Overlay** — Copy [LOCAL_OVERLAY_TEMPLATE.md](../governance/LOCAL_OVERLAY_TEMPLATE.md) to `governance/LOCAL_OVERLAY.md`. Declare CI Maturity (CM) and the project test command. Leave the constraints table empty until discovery writes rows.
4. **Methods** — Roll out one practice at a time ([Engineering methods adoption](ENGINEERING_METHODS_ADOPTION.md)).
5. **Optional profile** — Copy `vendor/superpowers/v7.1.0/` once and add a regular-file `governed-work` entry at each selected IDE's documented skill path (for example Cursor `.cursor/skills/` or VS Code/Copilot `.github/skills/`). Register the preset separately if Spec Kit templates should append kit mandate text.

Product tests start at CI Maturity CM1 when the project already has tests. A CM0 import does not invent them.

## Intuitive agent execution and install completeness

Links to upstream tools and studies open the public source for browsing.
For setup or verification, use the matching files from your pinned kit checkout.

Importing the kit snapshot or copying `governed-work` does **not** prove that an IDE loads the skill.
For each IDE, use its documented project-level skill/instruction paths and verify activation in a
fresh session with one bounded task. For operators who already granted autonomous AEP completion
in host `AGENTS.md`:

1. For Cursor, install **`.cursor/rules/autonomous-aep-execution.mdc`** (`alwaysApply: true`) from
   [`templates/autonomous-aep-execution.baseline.mdc.template`](https://github.com/rhemzal/AI_governance/blob/main/governance/experimental/spec_gates/templates/autonomous-aep-execution.baseline.mdc.template)
   (the full-stack installer copies that baseline when the file is absent). The
   [candidate template](https://github.com/rhemzal/AI_governance/blob/main/governance/experimental/spec_gates/templates/autonomous-aep-execution.mdc.template)
   is for an explicit trial and is not installed by default.
2. For VS Code + GitHub Copilot, merge a short route in `.github/copilot-instructions.md` to
   `.github/skills/governed-work/SKILL.md`; workspace Agent Skills are on-demand, so confirm the
   skill is actually selected in a fresh session. Do not claim Cursor Stop behavior from this route.
3. Keep the shared authorization sentence in `AGENTS.md` and ensure **`vendor/superpowers/v7.1.0/`**
   exists (procedure pin; not copied by the stack installer alone).

After any partial install, run
**[`check-opt-in-stack.sh`](https://github.com/rhemzal/AI_governance/blob/main/governance/experimental/spec_gates/check-opt-in-stack.sh)** and fix
reported gaps. Details: [`OPT_IN_STACK.md`](https://github.com/rhemzal/AI_governance/blob/main/governance/experimental/spec_gates/OPT_IN_STACK.md)
§ Intuitive agent execution and § Installation completeness; [`HOW_TO_IMPORT.md`](HOW_TO_IMPORT.md)
§ Activation.

**Named downstream example:** An authorized full opt-in trial recorded operator
practice in a host `docs/GOVERNANCE_OPERATOR.md` (trial merged on `main`,
disposable workflow acceptance, always-on AEP rule). Downstream repository and
commit identifiers are omitted from this public kit documentation.

### When Cursor finishes only part of an assignment

In the workspace where it happened, check the active repo/kit revision, the mandate in the host `AGENTS.md`, and the rule Cursor shows under **Customize → Rules**. Read the actual `.cursor/rules/autonomous-aep-execution.mdc` and compare its procedure path with the installed pin. The installer preserves a host-owned rule during refresh. Merge the candidate **After each milestone** paragraph into an existing rule for a trial, keeping the project's own paths and approval boundaries. Tier A can try the same short instruction in its existing host entry. Tier B can use the Cursor rule with its existing procedures. [Cursor rule modes](https://cursor.com/docs/rules) · [Candidate template](https://github.com/rhemzal/AI_governance/blob/main/governance/experimental/spec_gates/templates/autonomous-aep-execution.mdc.template)

For an implementation assignment, use **Agent** mode and name a user-visible result that can be checked independently. Save the exact model/build, last tool action, remaining criterion and whether the turn ended voluntarily, awaited a tool approval, hit an error/limit or was cancelled. In Plan mode the expected review point is the plan. [Agent and Plan modes](https://cursor.com/help/ai-features/plan-mode)

Try the [paired continuation task](https://github.com/rhemzal/AI_governance/blob/main/tooling/BENCHMARK_SCENARIOS.md#cursor-continuation-after-a-passing-milestone) in a window whose only workspace is the disposable tree, and confirm the rule mode there. A 2026-11-27 proxy run injected each rule into the prompt instead. Both texts finished the fixture, and the plan-only copy was left unedited, so that run does not clear the candidate for an adopter. The [upstream audit ledger](https://github.com/rhemzal/AI_governance/blob/main/usage/AUDIT_REPORT.md#cursor-ending-a-task-after-a-milestone-2026-11-27) records the boundary (maintainer-only; not imported — see [MAINTAINER_LEDGERS.md](./MAINTAINER_LEDGERS.md)). On a build that offers `/goal`, a long-lived goal is a second native option for work spanning turns. Compare it in a fresh chat with the same rule and task budget. Tier C's existing Stop verifier can check an appropriate task command where wired. Preserve user cancellation, permission decisions and an upper bound on follow-ups. [Cursor goals](https://cursor.com/docs/agent/overview) · [Cursor Stop contract](https://cursor.com/docs/hooks)

## Named downstream trial (operator authorization required)

**Scope and hosts:** Before tier C (full opt-in stack), read [Adoption scope, authorization, and hosts](./ADOPTION_SCOPE_AND_HOSTS.md). Default adoption is **`standard` + G2 + CM0 + tier A**. Tier B adds procedures without spec-gates. Assessment Recipes D/E end at tier A; other agents stay on tier A until their native instruction route is proven ([Other agents](./ADOPTION_SCOPE_AND_HOSTS.md#other-agents)).

Do not pick or modify another person's repository without explicit approval. When authorized:

1. Record repository, revision, and one task with acceptance criteria **before** the agent starts.
2. Use [How to import](HOW_TO_IMPORT.md) and [Opt-in work procedures](HOW_TO_IMPORT.md#opt-in-work-procedures) if the trial needs the procedure pin; use [FOR_EXISTING_PROJECTS](FOR_EXISTING_PROJECTS.md) agent context for overlay rows.
3. Write outcomes to an existing ledger (`specs/<feature>/progress.md`) or the research record. Do not add a parallel procedure tree.
4. Treat a disposable fixture or gate test as structural evidence only. Claim real downstream adoption only when the named checkout completes the authorized task.

Full opt-in stack installer (experimental): [`governance/experimental/spec_gates/OPT_IN_STACK.md`](https://github.com/rhemzal/AI_governance/blob/main/governance/experimental/spec_gates/OPT_IN_STACK.md). End-to-end sequence: [`FULL_OPT_IN_ADOPTION_PLAYBOOK.md`](./FULL_OPT_IN_ADOPTION_PLAYBOOK.md).

When using workflow `ai-governance`, supply the task's pre-selected shell verification in
the workflow `verify` input or set `TASK_ACCEPTANCE_CMD` before calling
`bash ci/run_task_acceptance_check.sh` directly. Read `specs/<feature>/acceptance-run-evidence.md`
after the workflow's final shell step.

Native Cursor **Stop** dispatch is separate from workflow runs and opt-in copy. The shell contract is in `ci/gate_tests/test_stop_hook_contract.py`; proving host dispatch needs a wired Cursor session (`research/SPEC_KIT_SPEC_GATES_PILOT.md`, claim card `native-stop-dispatch-unobserved`). Other IDE Stop integrations are not implied and need their own adapter and evidence.

## Related documents

- [How to import](HOW_TO_IMPORT.md)
- [Adoption bundles](ADOPTION_BUNDLES.md)
- [Local overlay and precedence](LOCAL_OVERLAY_AND_PRECEDENCE.md)
- [QUICKGUIDE](QUICKGUIDE.md) (Recipes D/E for adoption assessment prompts)
