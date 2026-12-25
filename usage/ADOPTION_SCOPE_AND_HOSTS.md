# Adoption scope, authorization, and hosts

_Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance)._

Start with the rules and a project entry point. Use this guide to decide whether to add agent procedures or IDE hooks, who can approve that step and how to verify it.

---

## What requires approval?

Links to upstream tools and studies open the public source for browsing.
For setup or verification, use the matching files from your pinned kit checkout.

| Claim                                                                                                 | Verdict                                                                                                                                                         |
| ----------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Full opt-in needs explicit authorization and a chosen working mode (acceptance command, ADR, mandate) | **Yes** — not a default import.                                                                                                                                 |
| Many repos should stay on the **bundle-only, project-agnostic** baseline                              | **Yes** — `minimal` / `standard` snapshot + host `AGENTS.md` + overlay is the default path ([Adoption bundles](./ADOPTION_BUNDLES.md)).                         |
| Full opt-in is tied to **one named machine** (for example a lab hostname)                             | **No** — eligibility is **repository + operator authorization + host capabilities**, not a hostname allowlist. A recorded dogfood host is evidence, not policy. |
| “Basic kit” means zero Cursor or agent tooling                                                        | **No** — optional **procedure pin** (Superpowers + `governed-work`) is still agnostic relative to spec-gates; see tier table below.                             |

Agents **must not** run `install-opt-in-stack.sh`, wire Stop hooks, or treat disposable fixture runs as downstream adoption without matching authorization in this document.

## IDE adapters

The adoption tiers describe policy and enforcement, not a particular editor. Keep one
project policy (`AGENTS.md` plus the local overlay) and add a small native entry point
for every IDE/harness the team uses. Do not assume that an instruction or skill file
under one IDE's directory is loaded by another IDE. A shared checkout can have several
entry points, but it still has one policy source and must not have concurrent agents
writing to it.

| IDE / harness            | Project instruction route                                               | Tier B `governed-work` entry                      | Evidence and limits                                                                                                                                                       |
| ------------------------ | ----------------------------------------------------------------------- | ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Cursor                   | Existing host `AGENTS.md`; optional `.cursor/rules/`                    | `.cursor/skills/governed-work/SKILL.md`           | Verify in a Cursor session. Tier C registers a Cursor Stop adapter; prove dispatch in Cursor separately.                                                                  |
| VS Code + GitHub Copilot | Existing host `AGENTS.md` plus merged `.github/copilot-instructions.md` | `.github/skills/governed-work/SKILL.md`           | Verify activation in a fresh Copilot session. VS Code agent hooks are Preview; Tier C registers a separate `agentStop` adapter whose native dispatch needs its own proof. |
| Other IDE / harness      | Its documented workspace instruction entry                              | Its documented workspace skill path, if supported | Treat as unvalidated until a fresh-session task proves discovery and routing; do not guess paths or infer feature parity.                                                 |

Use the IDE's supported, project-level paths. Merge pointers into existing instruction
files; never replace host instructions with a kit projection. For a multi-IDE checkout,
record which adapters were actually tested and which remain unverified.
Repeat the [Tier C window checks](./FULL_OPT_IN_ADOPTION_PLAYBOOK.md#for-agents-execute-when-the-operator-authorized-full-opt-in)
after switching IDE profiles, session targets, workspaces or remote hosts. A previous
log cannot establish the new session's mode or hook delivery.

### Other agents

Cursor and VS Code + GitHub Copilot are the documented adapters above. For Claude Code,
Gemini, Aider, Windsurf, Continue, or any other harness:

1. Keep one project policy: host `AGENTS.md` and `governance/LOCAL_OVERLAY.md`.
2. Merge a short pointer into that harness's native instruction file (for example
   `CLAUDE.md`, a project system prompt, or the tool's rules path). Do not overwrite
   host instructions with a kit projection.
3. Stay on **tier A** until a fresh session proves that the harness discovers the entry
   and follows daily vs high-risk rules. Do not install Superpowers / `governed-work`
   (tier B) or Stop / workflow adapters (tier C) by guessing paths.
4. Recipe paste from `usage/QUICKGUIDE.md` (A–E) works without a host-specific skill
   tree: the agent only needs to load the named kit documents.

Daily work and high-risk changes on tier A are technology-neutral. Tier B and C remain
host-specific until that host has a documented, tested route.

---

## Three adoption tiers

| Tier                                          | What you install                                                                                                                                                                                                            | Typical CI Maturity                                                 | Authorization                                                                                                                                                                                                                                                              |
| --------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **A — Project-agnostic governance baseline**  | `vendor/AI_governance/` via bundle import; host entry point + `governance/LOCAL_OVERLAY.md`; optional CM workflows from contract                                                                                            | **CM0** first; product tests at **CM1** when they already exist     | Project maintainer; no cross-repo mandate                                                                                                                                                                                                                                  |
| **B — IDE-routed agent procedures**           | Tier A + `vendor/superpowers/v7.1.0/` + one `governed-work` entry at each selected IDE's native skill path + optional Spec Kit preset                                                                                       | Same as tier A                                                      | Same; [HOW_TO_IMPORT § Opt-in work procedures](./HOW_TO_IMPORT.md#opt-in-work-procedures). **Does not** install spec-gates or Stop hook                                                                                                                                    |
| **C — Host-integrated verification workflow** | Tier A + B layers + experimental spec-gates **0.7.1** and host-specific Cursor/Grok `preToolUse` / Stop and VS Code Copilot `agentStop` adapters; `ai-governance` workflow, post-implement acceptance, local `specify` venv | Host declares CM; acceptance command is **real** shell (not `true`) | **Named downstream trial** or equivalent host ADR **before** install ([FOR_EXISTING_PROJECTS § Named downstream trial](./FOR_EXISTING_PROJECTS.md#named-downstream-trial-operator-authorization-required), [ADR-0017](../adr/ADR_0017_Opt_In_Stack_Installer_Template.md)) |

Tier C's spec-gates adapter and opt-in installer live under `governance/experimental/spec_gates/` and are **excluded from every import bundle** by `kit-manifest.yml`; these integrations remain experimental ([experimental spec-gates README](https://github.com/rhemzal/AI_governance/blob/main/governance/experimental/spec_gates/README.md), [ADR-0017](../adr/ADR_0017_Opt_In_Stack_Installer_Template.md)). Copy or invoke scripts only from a pinned `KIT_SOURCE` checkout after review.

The `.cursor/skills/governed-work/` path shown in the Tier B row is the Cursor adapter,
not a kit-wide requirement. VS Code + Copilot uses `.github/skills/governed-work/`;
other IDEs need their own documented and tested route. Tier C installs separate
host-specific Stop adapters; configured files and contract tests do not establish native
dispatch. Verify each adapter in its own IDE session.

**Middle ground:** Tier B plus a host-native always-on route can improve AEP UX. Cursor's `.cursor/rules/autonomous-aep-execution.mdc` is one such adapter; use another IDE's supported instruction mechanism only after verifying it in that IDE. This is still **not** tier C unless spec-gates, the authorized Stop integration, and workflow acceptance are installed.

**Expected repo size:** Tier A is mostly `vendor/AI_governance/` (bundle-dependent). Tier C adds spec-gates projection, hooks, and related trees — often **hundreds of tracked paths** in one adoption. That is normal, not a failed install; see [Adoption footprint (file counts and impact by tier)](./ADOPTION_REPO_FOOTPRINT.md).

---

## Repository eligibility (where tier C may run)

### Allowed when all are true

1. **Operator authorization** — written mandate: repository, kit pin (`KIT_REVISION`), one acceptance command, scope (spec-gates / Stop / workflow), and whether merge/push/deploy is in scope.
2. **Host authority** — you may change that repository’s `.cursor/`, `.github/`, `.specify/`, `ci/`, and `governance/` per host `AGENTS.md` and overlay.
3. **Acceptance chosen before stack install** — `ADOPTER_VERIFY_COMMAND` recorded in overlay; propagated to policy and `ci/adopter_task_acceptance_cmd.sh`.
4. **Review path** — ADR (or equivalent) for experimental stack; readopt report reviewed when bumping `vendor/AI_governance/`.

Execute tier C using [FULL_OPT_IN_ADOPTION_PLAYBOOK.md](./FULL_OPT_IN_ADOPTION_PLAYBOOK.md) and [OPT_IN_STACK.md](https://github.com/rhemzal/AI_governance/blob/main/governance/experimental/spec_gates/OPT_IN_STACK.md).

### Default to tier A (or B only) when any apply

| Situation                                                  | Use                                                                                                                                                              |
| ---------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Evaluation, URL assessment, Recipe D/E only                | Tier A; no experimental scripts                                                                                                                                  |
| Third-party or shared repo without explicit owner approval | Tier A only; **stop** — [FOR_EXISTING_PROJECTS](./FOR_EXISTING_PROJECTS.md)                                                                                      |
| CI runners without an interactive IDE session              | Use Tier A (+ host CI) for CI-only needs; Tier C still requires authorization, and native Stop dispatch cannot be claimed as verified there                      |
| “Try governed-work” with one task                          | Tier B + [HOW_TO_IMPORT § One live-project trial](./HOW_TO_IMPORT.md#one-live-project-trial) — **no** spec-gates, Stop, or `specify workflow run` for that trial |
| Disposable fixture / gate test workspace                   | Structural evidence only; **not** a named downstream checkout                                                                                                    |
| Reference URL in docs without adoption mandate             | Tier A assessment; do not install tier C “because the kit mentions a repo”                                                                                       |

Claiming downstream adoption in research or CHANGELOG requires the **named checkout** to complete the authorized task with recorded evidence — not an agent install on an unapproved repo.

---

## Host and environment (machines)

Policy is **capability-based**, not “only one lab hostname”.

### Tier C host should have

- Git, `python3`, `jq`, `sha256sum`, `curl`, [uv](https://docs.astral.sh/uv/), either **mikefarah** [yq](https://github.com/mikefarah/yq) on `PATH` or PyYAML for `python3`
- Network to install pinned Spec Kit CLI (`specify` v1.5.1) unless you pre-seed `.tools/specify-venv/`
- **Cursor** when proving Cursor Stop dispatch, or **VS Code + GitHub Copilot** when proving Copilot `agentStop` dispatch. VS Code hooks are Preview; workflow acceptance can run headless, but native dispatch must be observed in the matching IDE ([OPT_IN_STACK.md](https://github.com/rhemzal/AI_governance/blob/main/governance/experimental/spec_gates/OPT_IN_STACK.md))
- Sufficient disk and time for `install-and-project.sh` (maintainer projection on kit repo; adopter copy under `governance/experimental/spec_gates/`)

The installer does not change the Cursor sandbox setting. Cursor keeps the CLI sandbox choice across sessions ([OPT_IN_STACK.md](https://github.com/rhemzal/AI_governance/blob/main/governance/experimental/spec_gates/OPT_IN_STACK.md)).

### Special case: this kit repository (upstream)

There is no `vendor/AI_governance/` here. Maintainers may run **`install-opt-in-stack.sh --stack-only`** with `ADOPTER_VERIFY_COMMAND=bash ci/kit_maintenance_acceptance_cmd.sh` for **dogfood** of tier C ([ADR-0017](../adr/ADR_0017_Opt_In_Stack_Installer_Template.md)). That does not authorize tier C on every adopter clone.

### Recorded dogfood (non-normative examples)

These are **documented trials**, not an exclusive allowlist:

| Host role                | Example use                                                                             |
| ------------------------ | --------------------------------------------------------------------------------------- |
| Operator dev workstation | Interactive Cursor, full stack install, workflow runs                                   |
| Headless dev server      | SSH install, acceptance via `make test` / `make check-go`, push from authorized mandate |
| Laptop / GPU lab host    | Kit development, CI parity tests — tier C only when mandate covers that repo            |

If tier C fails on a host (missing uv, or no matching IDE session for the documented Stop proof), fix prerequisites or **defer** that integration claim — do not downgrade authorization rules.

### Tier C does not contain the agent shell

Full opt-in **does not sandbox** Cursor (or other) agent runtime. Gates primarily target
**git commits**, **projected policy**, and **Spec Kit workflow** steps — not every shell
command, ignored working-tree download, or side-environment `pip` install.

| Operator assumption              | Actual kit behavior                                                                                                                     |
| -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| Green `verify.sh --boundary git` | Staged/projected checks passed; **ignored** trees (e.g. `.tools/mamba-root/`) are out of scope                                          |
| `check-opt-in-stack` OK          | Stack **files** present; **not** vendor pin freshness, PyPI homonyms, or agent discipline                                               |
| Stop hook installed              | Runs on configured **Stop**; mid-session downloads are **not** blocked by spec-gates                                                    |
| Autonomous AEP rule              | Inline completion **without** `/governed-work`; **does not** replace `verify-acceptance` unless overlay mandates acceptance before push |
| Real acceptance command wired    | Enforced when **`run_task_acceptance_check.sh`** / workflow **`verify-acceptance`** runs — **not** on every ad-hoc agent commit         |

Record host effects (multi-GB toolchains, conda, unpinned `curl | tar`) in **project overlay**
and task mandate. Maintainer post-incident notes:
[POST_INCIDENT_AGENT_HOST_BOUNDARY_20261105.md](https://github.com/rhemzal/AI_governance/blob/main/research/POST_INCIDENT_AGENT_HOST_BOUNDARY_20261105.md).

---

## Agent stop conditions

Stop tier C work when:

- No written authorization for that **repository** and **effects** (commit/push/merge/deploy)
- `ADOPTER_VERIFY_COMMAND` unset or placeholder
- Readopt report conflicts require human merge and operator has not decided
- Request is assessment-only or another person’s repo without approval

Continue tier A/B read-only assessment when authorized.

---

## Related documents

- [HOW_TO_IMPORT.md](./HOW_TO_IMPORT.md) — import, opt-in copy, full stack pointer
- [FOR_EXISTING_PROJECTS.md](./FOR_EXISTING_PROJECTS.md) — maintainer sequence, named downstream trial
- [FULL_OPT_IN_ADOPTION_PLAYBOOK.md](./FULL_OPT_IN_ADOPTION_PLAYBOOK.md) — ordered tier C steps
- [ADOPTION_BUNDLES.md](./ADOPTION_BUNDLES.md) — what bundles include (and exclude)
- [ADOPTION_ENFORCEMENT_CONTRACT.md](./ADOPTION_ENFORCEMENT_CONTRACT.md) — CM0–CM3 gates
- [research/EXTERNAL_PROJECT_EVALUATIONS.md](https://github.com/rhemzal/AI_governance/blob/main/research/EXTERNAL_PROJECT_EVALUATIONS.md) — recorded downstream outcomes
- [research/POST_INCIDENT_AGENT_HOST_BOUNDARY_20261105.md](https://github.com/rhemzal/AI_governance/blob/main/research/POST_INCIDENT_AGENT_HOST_BOUNDARY_20261105.md) — tier C vs agent shell (advisory)
- [ADOPTION_REPO_FOOTPRINT.md](./ADOPTION_REPO_FOOTPRINT.md) — file-count expectations and impact by tier A–C
