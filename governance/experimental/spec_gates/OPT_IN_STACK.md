# Full opt-in stack install (adopter template)

Operator guide for copying the **experimental** full stack: kit readopt (optional),
Superpowers + governed-work, Spec Kit preset/workflow with post-implement acceptance,
spec-gates **0.7.1**, Cursor/Grok `preToolUse` and Stop, VS Code Copilot `agentStop`
adapters, and a local
`specify` venv.

This material is **not** in import bundles. Copy scripts from a pinned kit checkout or
run them from `KIT_SOURCE` after authorization (ADR + overlay acceptance command).

**Before tier C:** [Adoption scope, authorization, and hosts](../../../usage/ADOPTION_SCOPE_AND_HOSTS.md).

## Before you start

Check the existing kit path and Git index first. This installer owns a snapshot at
`vendor/AI_governance`. If it finds a case variant, linked vendor path, nested
checkout or kit submodule (including an uninitialized gitlink), it stops before
writing host files. Preserve the existing adoption. Do not copy, rename or delete
it to make installation pass. A submodule needs a separate reviewed integration.

1. Choose **`ADOPTER_VERIFY_COMMAND`** — the shell command that checks task acceptance
   (same string for workflow `verify` input, `TASK_ACCEPTANCE_CMD`, and spec-gates policy).
   Pick it **before** the agent runs. Empty input, `true`, `:`, and `exit 0` are refused
   before the installer saves configuration. The runner applies the same rule to a
   direct command, to a previously generated saved wrapper, and to the documented
   explicit command that runs that wrapper.
2. Record the decision in host `governance/LOCAL_OVERLAY.md` and an ADR when scope includes
   spec-gates or Stop hooks.
3. Install host tools: Git, `curl`, `jq`, `unzip`, `sha256sum`, [uv](https://docs.astral.sh/uv/),
   [cosign](https://docs.sigstore.dev/cosign/system_config/installation/) for a full or
   projecting stack install, and either **mikefarah** [yq](https://github.com/mikefarah/yq)
   or PyYAML for `python3`. The installer checks the tools required by the selected
   mode before it writes host files. `--bootstrap` and `--import-only` do not need
   the projection-only tools.

For kit maintenance only, use the matching helper and runner from this revision.
Older helpers printed a command without executing it. Rerun any verification
that relied on that output. Downstream projects should select their own outcome
check. The kit command runs the full gate suite (see [DEVELOPMENT](../../../DEVELOPMENT.md)).

```bash
export ADOPTER_VERIFY_COMMAND="bash ci/kit_maintenance_acceptance_cmd.sh"
export KIT_SOURCE="$(git rev-parse --show-toplevel)"
export KIT_REVISION="$(git rev-parse HEAD)"
bash governance/experimental/spec_gates/install-opt-in-stack.sh --stack-only
```

First install (no `vendor/AI_governance` yet). The default command imports
**standard** and **research**, copies the Superpowers pin with `cp -aL`, seeds
`governance/LOCAL_OVERLAY.md` and an `AGENTS.md` block only when those files are
absent, then installs the stack. It does not delete an existing snapshot.

```bash
export KIT_SOURCE=/path/to/AI_governance
export KIT_REVISION=<full-sha>
export ADOPTER_VERIFY_COMMAND="timeout 300s python -m pytest tests/your_scope -q"

bash "$KIT_SOURCE/governance/experimental/spec_gates/install-opt-in-stack.sh"
```

`--bootstrap` stops after the snapshot, pin, overlay, and `AGENTS.md` block
(no spec-gates download and no `specify` venv). Manifest conversion uses
mikefarah `yq` when it is installed, otherwise `python3-yaml`.

Adopter with existing `vendor/AI_governance` snapshot:

```bash
export KIT_SOURCE=/path/to/AI_governance
export KIT_REVISION=<full-sha>
export PREVIOUS_KIT_SHA=<previous-import-sha>
export ADOPTER_VERIFY_COMMAND="timeout 300s python -m pytest tests/your_scope -q"

bash "$KIT_SOURCE/governance/experimental/spec_gates/install-opt-in-stack.sh"
# Review vendor/AI_governance.readopt-report.md
bash "$KIT_SOURCE/governance/experimental/spec_gates/install-opt-in-stack.sh" --switch-snapshot
```

The first call stages `vendor/AI_governance.next` and the report, then stops.
The active snapshot stays in place. `--switch-snapshot` activates that reviewed
candidate once. It does not stage a second candidate, replace an existing report,
or delete `vendor/AI_governance.prev`. The switch refuses a missing candidate, a
repeat switch, an unrelated leftover report on a new readopt, and an occupied
`.prev`. If the second rename fails, the installer restores the previous active
tree when it can, or leaves `.prev` in place for recovery.

Activating the snapshot and finishing the installation are separate outcomes.
After `--stack-only` or a full install, the installer runs the completeness
check and returns that check's status. A blocking gap leaves the reviewed tree
active, keeps `.prev`, local edits and a preserved `governed-work` entry, and
prints no success banner. Do not run `--switch-snapshot` again. Repair the
reported gaps, then run `check-opt-in-stack.sh` and
`ci/run_task_acceptance_check.sh` with the saved command. Advisory profile gaps
still succeed by default. `--strict` remains opt-in on the checker.

Rollback after a completed switch, only when `.prev` is present:

```bash
set -euo pipefail
test -d vendor/AI_governance.prev
test -d vendor/AI_governance
test ! -e vendor/AI_governance.rollback
mv vendor/AI_governance vendor/AI_governance.rollback
mv vendor/AI_governance.prev vendor/AI_governance
rm -rf vendor/AI_governance.rollback
```

Optional: `ADOPTER_BUNDLES="standard research"` (default) for readopt when you need
`research/experiments/spec_kit_spec_gates/dependencies.txt` under vendor.

## Current window settings

A full or `--stack-only` install offers a manual VS Code process task. The installer
creates `.vscode/tasks.json` only if absent. Existing task files, including JSON with
comments, stay byte-for-byte intact. Linked task paths are skipped. To integrate into
existing tasks, review the output below and add the single object to the host's
`tasks` array if appropriate. Avoid duplicate labels and inspect any existing task
before running it. A kit checkout can also use `--install-task` locally.

```bash
python3 -I -B governance/experimental/spec_gates/ide_profile.py --print-task
python3 -I -B governance/experimental/spec_gates/ide_profile.py --check-task
```

1. In a trusted VS Code window select **Copilot** as the session target. Check the
   actual session mode and preserve the project's approvals, sandbox and budget.
   Consider Autopilot for an authorized multi-step outcome. Keep interactive mode
   for decisions needing ongoing input. Evaluate advanced checking in a separate trial.
2. Run **Tasks: Run Task** → **Tier C - check current Copilot settings** in that folder.
   The [task variables](https://code.visualstudio.com/docs/reference/variables-reference#_configuration-variables)
   supply two settings on each invocation. The task runs Python 3 (`python3` or
   `python` on Windows). No profile names, transcripts or settings files are collected.
3. Repeat after changing profile, workspace, target, client version or remote host.
   The installed Copilot instruction requests one reminder when the check is unavailable.
   The shell checker repeats the advice on each run. There is no background watcher,
   automatic task on folder open or persistent success flag.
4. For Cursor, check **Always Apply** for the project rule and inspect the current
   Cursor hooks diagnostics. Run a fresh native Stop trial in the selected client
   before making any claim about delivery.

| Observation                                              | Action                                                                                                                                                                        |
| -------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `chat.useHooks` is OFF (task exit 1) or unknown (exit 2) | Review User settings and organization policy with the operator. Copilot repository hooks depend on those controls. A workspace value cannot authorize them.                   |
| `chat.useHooks` is ON (exit 0)                           | Confirm actual delivery separately. An old log can belong to another window.                                                                                                  |
| `chat.autopilot.advanced.enabled`                        | Optional experiment for Autopilot only. ON selects a separate evaluator in supported builds. OFF is a valid baseline. Either value leaves the hook diagnostic exit unchanged. |
| A setting cannot be resolved, or the task cannot launch  | Mark the observation unknown. Check the current Settings UI and session directly. Older builds can fail variable resolution before starting Python.                           |

A shell can check the task definition only. Settings are advisory and do not change
`--strict`, acceptance, or Stop decisions. Keep ordinary interactive work available.
If the client couples a mode to broader permissions, skip that trial. A quality gate
can be green while an assigned outcome is still missing. Validate the public result.

See [profiles](https://code.visualstudio.com/docs/configure/profiles),
[Copilot hook settings](https://code.visualstudio.com/docs/agents/reference/ai-settings),
[Autopilot and permissions](https://code.visualstudio.com/docs/agents/run/approvals).

## After install

A new shell records the command saved at install, with no extra variable:

```bash
bash ci/run_task_acceptance_check.sh
```

An explicit `TASK_ACCEPTANCE_CMD`, including the workflow `verify` input, is used
instead of that saved command. The runner records `Task outcome: NOT ASSESSED`
separately from `Acceptance command status: PASS` or `FAIL` and `Result: exit N`;
it exits with the command's code. A passing command records execution only and
does not establish task acceptance, which needs separate acceptance-criteria
evidence. When neither an explicit command nor
`ci/adopter_task_acceptance_cmd.sh` is present, a kit checkout uses the command
printed by `ci/kit_maintenance_acceptance_cmd.sh --print`. Never save the
`--print` form as verification. If the helper is missing,
fails, or prints no command, the runner exits 2 and writes no evidence.

```bash
source scripts/activate-governance-specify-env.sh
export TASK_ACCEPTANCE_CMD="bash ci/adopter_task_acceptance_cmd.sh"

bash .specify/gates/verify.sh --boundary git
bash governance/experimental/spec_gates/check-opt-in-stack.sh
specify workflow run ai-governance \
  --input spec="…" \
  --input verify="bash ci/adopter_task_acceptance_cmd.sh"
```

The installer does not change the Cursor sandbox. Cursor keeps that CLI setting
across sessions ([sandbox controls](https://cursor.com/docs/cli/overview#sandbox-controls)).
On a repeat install, existing Cursor hooks, Spec Kit workflow entries, the local
`governed-work` skill, and an existing Cursor rule stay in place. Each selected kit
hook and workflow is added once. A hooks or registry file that already contains those
entries is left byte-for-byte unchanged. A conflicting host file is left unchanged and
named in the installer output. The pinned acceptance runner is refreshed from the kit.
Each install rewrites `ci/adopter_task_acceptance_cmd.sh` from `ADOPTER_VERIFY_COMMAND`.

The installer patches the pinned spec-gates 0.7.1 commit-msg source before projection; an unsupported source layout fails the install rather than silently dropping this behavior. With projected hooks, the commit-msg hook automatically removes Copilot's exact `Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>` trailer. Other `Co-Authored-By` trailers remain rejected.

The Cursor/Grok `preToolUse` adapter delegates to the projected Claude gate
hooks, preserves `allow`/`deny`/`ask` responses, and denies adapter errors. Its
hook registrations use `failClosed: true`. Grok's current native reference says
`ask` is accepted but not enforced for `preToolUse`; returned `ask` is therefore
not proof that a host will prompt. Contract tests do not establish native
dispatch. Verify in the target host before relying on its prompt behavior; see
the [adapter notes](./README.md#pretooluse-adapter-cursor--grok-agents-window).

### Verifying native Cursor Stop (optional)

`check-opt-in-stack.sh` reporting **Cursor Stop hook configured** only means `.cursor/hooks.json`
declares a `stop` step — not that Cursor has ever **dispatched** it during a real agent turn.

| What counts as evidence                                                                                                      | What does not                                                                            |
| ---------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| A new line in `.cursor/hooks/stop-invocations.jsonl` after a normal agent completion (Stop) while the recorder marker exists | Running `bash .cursor/hooks/kit-verify-stop.sh` by hand from a shell                     |
| Hooks output channel / Cursor hooks diagnostics showing the `stop` command executed                                          | `python3 -m unittest … test_stop_hook_contract` alone (contract test, not host dispatch) |
| A short note in your overlay or ops doc with host Cursor version + one pasted JSON line                                      | Harbor or `cursor agent --print` runs (they do not prove IDE Stop)                       |

**Recorder (recommended for one trial):** create an empty file
`.cursor/hooks/record-stop-invocations`. When the hook runs, the Stop script appends one JSON
object per invocation to `.cursor/hooks/stop-invocations.jsonl` (see
`.cursor/hooks/kit-verify-stop.sh`). Rows may include `lock_skipped` and `policy_sha256`.
If `verify.sh` skipped gates because another agent-boundary run held
`.specify/gates/.lock`, the adapter asks for an UNVERIFIED report once instead of
allowing — do not treat `allow`/`pass` as proof when `lock_skipped` is true.
Remove the marker when done; keep the log out of version control or copy a row into an
internal note. The kit may gitignore the live `jsonl` when present.

Use the **Cursor IDE** workspace for this check — that is where Stop hooks are expected to fire
at end-of-turn. Host behavior varies by Cursor build; see scaffold and examples in
[`research/experiments/cursor-stop/README.md`](../../../research/experiments/cursor-stop/README.md)
(also under `vendor/AI_governance/research/experiments/cursor-stop/` after bundle import).

### Verifying native VS Code Copilot `agentStop` (optional)

The checker reporting **VS Code Copilot agentStop hook configured** means the config and
script are present and recognized. It does not prove that VS Code dispatched the hook.
VS Code agent hooks are Preview; recheck the [VS Code hooks documentation](https://code.visualstudio.com/docs/copilot/customization/hooks)
for the installed version and use a Copilot agent session with hook support enabled.
On Windows, the hook launches Python through PowerShell, but the verifier itself is Bash;
Bash must also be available on `PATH`.

| What counts as evidence                                                                                   | What does not                                                                                              |
| --------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| A new `.github/hooks/stop-invocations.jsonl` record correlated with a fresh VS Code Copilot agent session | Running `.github/hooks/kit-verify-stop.py` directly from a shell                                           |
| Copilot Hooks output showing the configured `agentStop` command executed during that session              | `python3 -m unittest … test_vscode_stop_hook_contract.py` alone (adapter contract test, not host dispatch) |
| A short overlay or ops note with VS Code version, session target, result, and the matching minimal record | Hook config or script presence by itself                                                                   |

For one trial, record the current log line count, create the empty marker
`.github/hooks/record-stop-invocations`, then complete a normal task in a fresh VS Code
Copilot **agent** session. Confirm both a new minimal record and the corresponding hook
execution in the Copilot Hooks output. The recorder writes timestamp, source,
decision, verifier status, and optional `lock_skipped` / `policy_sha256`; it does not
record prompts or session identifiers. An agent lock-skip (verify exit 0 while gates
were deferred) is retried after waiting for the holder; a skip that remains becomes
a block + UNVERIFIED reason, not an allow. Remove
the marker when finished. Keep the ignored JSONL log out of version control; the checker
only reports that a log is present and still asks the operator to correlate it with a
fresh session and host version.

#### Docker and Harbor evidence limits

A Docker smoke with a synthetic hook payload and fake verifier can validate the adapter's
process contract in an isolated Linux environment. It cannot show that VS Code emitted or
dispatched `agentStop`. Keep the smoke fixture separate from the host checkout; do not
mount the Docker socket or treat a container result as native-host evidence.

The kit's optional Harbor scenarios are maintainer agent-behavior evaluations. Their
oracle/nop controls and Cursor CLI jobs do not start a VS Code Copilot agent session, so
their rewards cannot verify Copilot hook dispatch. See
[`research/experiments/harbor/README.md`](../../../research/experiments/harbor/README.md)
for their scope and limits. Native dispatch still requires the fresh VS Code session,
matching Copilot Hooks output, and a correlated recorder entry described above.

## Intuitive agent execution (no `/governed-work` ritual)

Skills under `.cursor/skills/` are **optional** in Cursor: the model may never load
`governed-work` unless you type `/governed-work`. That feels like a second “start AEP”
step even when `AGENTS.md` already grants an autonomous mandate.

**Principle:** put the execution contract in an **always-on project rule**, not only in
a skill.

| Mechanism                                                          | Role                                                                                                         |
| ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------ |
| `AGENTS.md` + overlay                                              | **Authority** — what the operator already authorized                                                         |
| `.cursor/rules/autonomous-aep-execution.mdc` (`alwaysApply: true`) | **Behavior** — phrases like “finish all AEP items” run inline via `executing-plans`                          |
| `.cursor/skills/governed-work/SKILL.md`                            | **Optional** routing doc; not required when the rule is present                                              |
| `vendor/superpowers/v7.1.0/`                                       | **Procedures** — `executing-plans`, TDD, debugging (installer does **not** copy this pin; see Phase B below) |

The stack installer copies
[`templates/autonomous-aep-execution.baseline.mdc.template`](./templates/autonomous-aep-execution.baseline.mdc.template)
to `.cursor/rules/autonomous-aep-execution.mdc` when that file does not exist. The
[candidate template](./templates/autonomous-aep-execution.mdc.template) stays available
for an explicit trial and is not installed by default. Customize ledger paths and ADR
references for your project, then add one sentence in `AGENTS.md` that natural-language
AEP requests are sufficient (see authorized dogfood trials). An existing rule is kept on reinstall.

Reload the Cursor workspace after adding or changing rules.

### Cursor warning on `speckit-checklist` (5000+ tokens)

`specify init --integration cursor-agent` installs a monolithic `SKILL.md` (~22 KB) from
upstream Spec Kit. Cursor flags skills whose **SKILL.md** exceeds ~5000 tokens. The kit
ships a split skill (`SKILL.md` + `checklist-full-procedure.md`) and
`install-opt-in-stack.sh` **overlays** it after spec-gates install. Refresh an existing
repo with `--stack-only` and `SKIP_READOPT=1` / `SKIP_SPEC_GATES=1` if you only need the
skill fix, or copy the two files from `KIT_SOURCE/.cursor/skills/speckit-checklist/`.

## Installation completeness

Install phases are **not** one button unless you completed every prerequisite. Partial
install is common (readopt stopped for review, bundle imported without procedures, stack
refreshed without Superpowers pin). **`check-opt-in-stack.sh`** prints what is missing and
what will not work:

```bash
bash governance/experimental/spec_gates/check-opt-in-stack.sh
bash governance/experimental/spec_gates/check-opt-in-stack.sh --strict   # exit 1 on any gap
```

When a Tier C wrapper or copied installer is present, a missing Spec Kit
environment or projected verifier is a blocking gap. The default and `--strict`
checks both report an incomplete Tier C install and exit 1. On that same Tier C
host, a preserved `governed-work` entry is incomplete until every Superpowers
path, the version string and the pin commit match `vendor/superpowers/v7.1.0`.
Keep at least one path to that pin and the complete version and commit on
one line in the [shipped format](../../../usage/HOW_TO_IMPORT.md). The check
ignores unrelated project commits and rejects conflicting pin declarations.
A failed or missing Superpowers `SHA256SUMS` check is also blocking there.
The checker does not rewrite that local file. Profile-switch reminders and
unverified native dispatch stay advisory.

| Gap                                                                     | Typical symptom                                                                 |
| ----------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| No `vendor/superpowers/v7.1.0`                                          | Inline AEP / `executing-plans` paths missing; governed-work points at empty pin |
| No `.cursor/rules/autonomous-aep-execution.mdc`                         | You must invoke `/governed-work`; “udělej AEP” behaves like normal chat         |
| No `.github/skills/governed-work/SKILL.md` or Copilot instruction route | VS Code Copilot has no installed workspace skill route                          |
| No `AGENTS.md` mandate merge                                            | Agent has no standing authority to run the full chain                           |
| `vendor/AI_governance.next` not switched                                | Policy snapshot stale; readopt incomplete                                       |
| No `.tools/specify-venv`                                                | `specify workflow run` fails                                                    |
| No projected `.specify/gates/`                                          | Pre-commit / Stop verify missing                                                |
| No valid `.github/hooks/ai-governance.json` or hook script              | VS Code Copilot `agentStop` adapter is not configured                           |
| No acceptance wrapper in `ci/`                                          | Workflow `verify-acceptance` and gates `adopter-verify` fail                    |

The installer runs this check after `--stack-only` and a full install
(non-strict) and returns the checker's status. A blocking `[missing]` line makes
the installer fail. Advisory `[gap]` lines do not. Treat remaining `[missing]`
lines as an incomplete install even when the snapshot is already active.

### What this check does not prove

| Non-goal                                                                  | Operator mitigation                                                                                                                  |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| Agent cannot run install scripts or fill gitignored dirs (e.g. `.tools/`) | Overlay + mandate; disk quotas; explicit authorization per script                                                                    |
| PyPI name collisions (e.g. unrelated `pychrono` vs Project Chrono)        | Product docs + overlay row; never `pip install` the wrong name into `.venv`                                                          |
| `vendor/AI_governance/` matches the `KIT_SOURCE` used for `--stack-only`  | Readopt and cite one SHA in overlay; run check from **vendor** copy after readopt                                                    |
| Every commit ran workflow `verify-acceptance`                             | Use workflow for gated tasks; require `bash ci/run_task_acceptance_check.sh` before push when using inline AEP                       |
| Native Stop blocked mid-session shell                                     | Documented gap; see [POST_INCIDENT_AGENT_HOST_BOUNDARY_20261105.md](../../../research/POST_INCIDENT_AGENT_HOST_BOUNDARY_20261105.md) |

When **`autonomous-aep-execution.mdc`** is present, add overlay text that **push/merge**
requires recorded acceptance (same command as `ADOPTER_VERIFY_COMMAND`), even when the
agent does not invoke `/governed-work`.

## Files produced in the host repo

| Path                                                                          | Role                                                          |
| ----------------------------------------------------------------------------- | ------------------------------------------------------------- |
| `governance/experimental/spec_gates/`                                         | Adapter copy + `policy.adopter.json`                          |
| `ci/adopter_task_acceptance_cmd.sh`                                           | Generated wrapper for `ADOPTER_VERIFY_COMMAND`                |
| `ci/run_task_acceptance_check.sh`                                             | Evidence runner (from kit)                                    |
| `.specify/gates/`                                                             | Projected spec-gates runtime                                  |
| `.tools/specify-venv/`                                                        | Pinned Spec Kit CLI                                           |
| `scripts/activate-governance-specify-env.sh`                                  | PATH helper                                                   |
| `.cursor/rules/autonomous-aep-execution.mdc`                                  | Optional alwaysApply rule (template; customize mandate paths) |
| `.github/skills/governed-work/SKILL.md` and `.github/copilot-instructions.md` | Copilot workspace skill and merged instruction route          |
| `.github/hooks/ai-governance.json` and `kit-verify-stop.py`                   | Copilot `agentStop` hook configuration and adapter            |

**Why so many files:** the table above is only a short list of roots; the projected spec-gates tree and kit snapshot contain **many small files** — see [Adoption footprint (file counts and impact by tier)](../../../usage/ADOPTION_REPO_FOOTPRINT.md).

## Related

- [**Full opt-in adoption playbook** (humans + agents)](../../../usage/FULL_OPT_IN_ADOPTION_PLAYBOOK.md)
- [Adoption footprint (file counts and impact by tier)](../../../usage/ADOPTION_REPO_FOOTPRINT.md)
- [HOW_TO_IMPORT.md](../../../usage/HOW_TO_IMPORT.md) § Opt-in work procedures
- [FOR_EXISTING_PROJECTS.md](../../../usage/FOR_EXISTING_PROJECTS.md) named downstream trial
- [README.md](./README.md) adapter details
