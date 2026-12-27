# ADR 0017: Opt-In Stack Installer Template

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it, preserve this line._

## Status

Accepted — 2026-11-04.

## Context

Named downstream trials (for example an authorized checkout on a
`trial/governance-full-opt-in` branch) need a repeatable way to deploy **all**
opt-in layers: kit readopt, Superpowers +
governed-work, Spec Kit preset/workflow with post-implement acceptance, experimental
spec-gates, Cursor Stop hook, and a local Spec Kit CLI venv.

`usage/HOW_TO_IMPORT.md` documents manual copy blocks for procedures only. Operators
otherwise reimplemented the same sequence by hand. Policy and acceptance commands
are **host-specific**; the kit must not bake in one adopter's pytest scope or product
commands.

ADR-0016 added workflow acceptance and kit maintenance defaults. ADR-0004 keeps
spec-gates experimental and outside import bundles.

## Decision

1. Add **`governance/experimental/spec_gates/install-opt-in-stack.sh`** — parameterized
   installer driven by **`ADOPTER_VERIFY_COMMAND`**, optional readopt
   (`PREVIOUS_KIT_SHA`, `ADOPTER_BUNDLES`), and kit pin env vars.
2. Generate host files: `policy.adopter.json`, `ci/adopter_task_acceptance_cmd.sh`,
   copied adapter under `governance/experimental/spec_gates/`, and standard opt-in
   procedure paths from the pinned `KIT_SOURCE`.
3. Document operators in **`OPT_IN_STACK.md`**; link from `HOW_TO_IMPORT.md` and
   `FOR_EXISTING_PROJECTS.md`.
4. Add **`ci/gate_tests/test_install_opt_in_stack.py`** for installer syntax and
   policy shape smoke checks only (no live spec-gates install in CI).
   **Amendment (2026-11-27):** the installer merges Cursor hook commands and Spec Kit
   workflow registry entries instead of replacing those JSON files. It keeps an
   existing governed-work skill, Cursor rule, and a differing `ai-governance` workflow
   file, and names each kept file. It installs the baseline Cursor rule when none
   exists; the candidate continuation template is not copied automatically. It does
   not invoke the Cursor CLI and does not change the sandbox setting. The acceptance
   runner and uncommitted-diff helper are refreshed from the pinned kit. Each install
   still rewrites `ci/adopter_task_acceptance_cmd.sh` from `ADOPTER_VERIFY_COMMAND`.
   The preservation fixture runs `--stack-only` with spec-gates downloads skipped.

5. **Amendment (2026-12-21).** A profile switch can invalidate a previous
   observation while leaving project files unchanged. Use a manual VS Code
   process task with fresh configuration substitutions on each run. Preserve
   existing tasks and settings. The installed instruction and the stack checker
   remind the operator to recheck after a switch. A shell alone reports unknown
   window settings. No watcher, automatic execution on open, permission change
   or required Autopilot mode. Track setting observations, native dispatch and
   task completion separately. A project quality check has no session-to-plan binding.
6. Refuse a conflicting kit checkout or gitlink before changing host files. The
   snapshot installer cannot safely infer a migration from submodule adoption.
   This decision preserves existing paths even on case-sensitive filesystems.
7. **Amendment (2026-12-26).** Readopt stages `.next` and the report, then stops.
   `--switch-snapshot` activates that reviewed candidate once, keeps `.prev`, and
   refuses a missing candidate, a repeat switch, or an occupied `.prev`. The
   installer refuses empty or no-op `ADOPTER_VERIFY_COMMAND` values before saving
   them. Full and projecting installs check `cosign`, `unzip`, and `jq` before
   host writes. `--bootstrap` and `--import-only` stay usable without those
   projection tools. The checker reports an incomplete Tier C runtime and a
   stale `governed-work` pin without rewriting local instructions.
8. **Amendment (2026-12-27).** After `--stack-only` or a full install, the
   installer returns the completeness checker's status. A blocking gap is not a
   finished install. Snapshot activation can still succeed while the installer
   fails: keep `.prev`, the report, local edits and a preserved skill, skip the
   success banner, and tell the operator to repair the gaps without switching
   again. Earlier boundary-gate and saved-acceptance failures still stop the
   installer. Advisory profile gaps remain non-blocking by default.

Out of scope: mandatory adopter adoption, changing import bundles, promoting
spec-gates to required checks, or claiming downstream trial outcomes.

## Consequences

Authorized adopters can copy or invoke one script after choosing an acceptance command.
The kit dogfood repo can run `--stack-only` with `ci/kit_maintenance_acceptance_cmd.sh`.
Experimental material remains outside standard bundle copies.

## References

- `governance/experimental/spec_gates/OPT_IN_STACK.md`
- `adr/ADR_0016_Workflow_Post_Implement_Acceptance.md`
- `usage/HOW_TO_IMPORT.md` § Opt-in work procedures
