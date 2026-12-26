# Spec Kit + spec-gates pilot — 2026-11-01

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it into another repository, keep this line to preserve traceability._

This is an advisory experiment, not an adoption decision or a new mandatory gate.
Its purpose is to determine whether upstream scaffolding and gate execution can
replace some locally maintained integration infrastructure while preserving this
kit's policy, host instructions and evidence contract.

## Outcome and replacement decision

**Overall status: PARTIAL.** The deterministic integration slice is VERIFIED in
the environment below. The Cursor usability follow-up later in this file is the
current adapter decision: modify the experimental stop script, and do not promote
it. Downstream usefulness and cross-version upgrades remain NOT RUN. This is
sufficient to keep the candidates, not to adopt them in production or retire this kit.

The observed result is **65/65 expected observations matched**. This count includes
setup checks and **six observations of known permissive behavior**, not 65 security
guarantees. The upstream projection ran 18 canaries: 15 violations were blocked,
zero were accepted and three optional formatter/linter canaries were skipped.

| Decision                                                                  | What the evidence supports                                                                                                                                                                                                     |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Keep AI_governance policy and architecture guidance                       | Installation preserved sentinel instructions, but no experiment established equivalent reasoning, action authority or proportional governance in either candidate.                                                             |
| Keep the existing test-evidence validator                                 | spec-gates successfully invokes it as a named custom gate. The validator contributes rejection of stale or incomplete observations; the dispatcher does not independently supply those semantics.                              |
| Candidate replacement: scaffolding and instruction/skill distribution     | Spec Kit initialized Claude, Codex and Cursor integrations while preserving host files in these fixtures. This can reduce custom distribution code if the native hosts load the resulting files correctly.                     |
| Candidate replacement: repetitive hook dispatch and projection management | spec-gates projected working Git/Claude hooks, retained existing settings, rejected a real commit and preserved local runtime edits. Reapplying the same version was idempotent.                                               |
| Defer production activation                                               | Native-host behavior, CI enforcement, policy ownership, actual workflow benefit and upgrade/removal recovery still require a bounded local/adopter trial. No current infrastructure is deleted or replaced by this experiment. |

This answers the testing question: a mostly documentary governance kit does not
need invented application code or a broad application test suite for a market
review. An executable-integration recommendation does need **behavioral tests of
the recommended tools**. A disposable repository containing a text-file check,
synthetic evidence records and existing validator code is sufficient for this
first slice. Real application changes belong in the later adopter trial.

## Tested inputs and environment

| Input                    | Exact identity / scope                                                                                                                                                                 |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| AI_governance base       | `873df7e982ed953181d6526e7866b0bd34d2fa0d`                                                                                                                                             |
| Spec Kit                 | v1.2.5, commit `4572a67fe0e72a6837e2d7bb0fda875bc41482e5`                                                                                                                              |
| spec-gates               | v0.5.0, commit `8a5a0e8a58aa548ad3dbba6f61e772c73cde50ae`                                                                                                                              |
| Host                     | Linux; Python 3.12.14; Git 2.51.1; jq 1.7; Bash; isolated Python environment installed with uv 0.13.4                                                                                  |
| Installation             | Actual Specify wheel built from the pinned source; extension installed by `specify init --extension <pinned-source>/extension`. No manual runtime transplant or upstream source patch. |
| Dependency snapshot      | [dependencies.txt](experiments/spec_kit_spec_gates/dependencies.txt); transitive versions observed in this run, not an ongoing security-maintenance promise                            |
| Runner / evidence helper | SHA-256 values recorded in [evidence.json](experiments/spec_kit_spec_gates/evidence.json); the existing helper was copied byte-for-byte into the fixture                               |
| Native executables       | Claude Code, Codex and Cursor were unavailable. `--ignore-agent-tools` tests scaffolding only.                                                                                         |

The extension's source-directory installation path was tested, not the downloaded
release ZIP, its signature, or catalog trust flow. The pinned upstream checkouts
were checked for tracked modifications before the run. Gates ran in a synthetic
Claude fixture; Codex and Cursor received scaffolding/preservation checks only.

The approved experimental policy enabled two custom checks: an actual text-file
assertion and the existing evidence validator. Optional formatting/Markdown/shell
lint and continuous specification acceptance were not enabled. Attestation and
parity checks remained enabled. Branding and protected-change-trailer preferences
were disabled in this synthetic policy; this is not a proposed downstream policy.
Upstream canaries exercise some of those features independently.

## Results and limits

All command invocations, exit codes and output are retained in
[evidence.json](experiments/spec_kit_spec_gates/evidence.json). Its `results.records`
reference transcript keys in `transcripts`. The evidence contains synthetic
fixtures, not production data. “Agent/Git/CI labels” below mean direct runtime
invocations with the corresponding boundary argument, unless an actual hook or
Git command is explicitly named.

| Check                                                              | Observed outcome                                                                                  | Meaning / limit                                                                                                                                                            |
| ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Initialization for Claude, Codex and Cursor                        | Exit 0; skills exist; host `AGENTS.md`, `CLAUDE.md` and constitution preserved byte-for-byte      | File generation works; no proof that a live agent loads or follows them.                                                                                                   |
| Projection and same-version reapply                                | Exit 0; existing deny permission and Stop hook remain; no duplicate hooks; policy bytes preserved | Supports an adapter/distribution pilot. Not a version upgrade, uninstall or existing third-party hook-manager test.                                                        |
| Upstream canaries                                                  | 18 run: 15 blocked, 0 accepted, 3 skipped                                                         | Prettier, markdownlint and shellcheck absent and not policy-enabled. They were not counted as passing checks.                                                              |
| Correct text fixture and synthetic complete evidence               | Exit 0 at all three boundary labels                                                               | A positive control for execution and schema assessment. Synthetic reports do not assert real tests happened.                                                               |
| Actual text-file assertion fails                                   | Exit 2 at all three labels                                                                        | Named command executes and its failure propagates.                                                                                                                         |
| Stale state / missing required check / incomplete required cleanup | Exit 2 at all three labels                                                                        | Existing validator rejection propagates through spec-gates. Expected state was independently supplied by the fixture runner.                                               |
| Missing executable / command exceeds gate timeout                  | Exit 2 at all three labels                                                                        | These controls were not silently skipped or converted into success.                                                                                                        |
| Actual Git commit                                                  | Valid fixture commits; invalid fixture commit exits 1; HEAD unchanged                             | Real local Git invocation reaches the projected hook. Git hooks remain locally bypassable; a separate CI boundary is still needed.                                         |
| Direct Stop hook, first failed stop                                | Exit 2                                                                                            | Shell-level hook contract blocks; actual host dispatch/recovery remains untested.                                                                                          |
| Direct Stop hook, `stop_hook_active=true`                          | Exit 0 despite the failing fixture                                                                | **Known limit:** loop guard allows another stop; do not equate session termination with verified completion.                                                               |
| Invalid policy                                                     | Direct CI-labelled runtime exits 1; Stop hook exits 0 with a diagnostic                           | **Known limit:** runtime refusal can allow the agent to stop. A failed gate and an unavailable gate are different states.                                                  |
| Missing executable runtime                                         | Stop hook exits 0                                                                                 | **Known limit:** an unprojected/broken installation does not itself block completion at this boundary.                                                                     |
| Replace real check with `true`, keep invalid text fixture          | Exit 0 at all three labels                                                                        | **Known limit:** dispatchers and self-reported evidence cannot prove meaningful coverage or authentic execution. A trusted runner and reviewed policy are still necessary. |
| Local runtime edit                                                 | Projection check exits 3 and retains the edit                                                     | Local modifications are not silently overwritten; policy for resolving them still needs a human/adopter decision.                                                          |
| Restored inputs                                                    | All three labels return exit 0; original instruction files intact                                 | Negative fixtures were repaired and the retained host is usable for follow-up.                                                                                             |

The six permissive observations above (three no-op successes and three Stop-hook
cases) match documented/implemented behavior. They are not repaired by weakening
the acceptance criteria, and they prevent a claim of universal enforcement.
Direct `--boundary ci` execution does not prove GitHub Actions is configured,
required for merging, or protected from modification.

**Repair record:** initial run had one harness error: it attempted a write through
the projected `project.sh` instead of the installed extension copy. Upstream
correctly refused with exit 2. Repair attempt 1 used the documented installed path,
retained refusal as a negative control and reran the complete fixture. The canary
assertion was also made tolerant of optional installed linters; actual skipped
counts remain recorded. No upstream code or kit validator changed. Initial results
and the refusal transcript are retained in `repair_attempts`; one of two allowed
repair attempts was used.

**Kit regression check:** `timeout 60s python3 -m unittest discover -s ci/gate_tests -v`
ran 35 tests: 33 passed, two permission-specific cases skipped because this host
runs as root. See [kit-gate-tests.txt](experiments/spec_kit_spec_gates/kit-gate-tests.txt).
An unprivileged CI runner is required to exercise those two cases. This suite
checks the existing reference gates, not native coding agents.

## Reproduce the deterministic slice

Use a Linux/WSL shell with Python 3.12, uv, Git, Bash, jq, `timeout`, `cmp` and
SHA-256 utilities. Start in an AI_governance checkout containing this report and
runner. This creates a fresh directory outside that checkout; it installs no
global tool and does not activate hooks in AI_governance or an adopter repository.
Review the pinned sources before executing their installers/hooks.

```bash
set -euo pipefail
kit_root="$(git rev-parse --show-toplevel)"
pilot_root="$(mktemp -d "${TMPDIR:-/tmp}/ai-governance-pilot.XXXXXX")"
timeout 90s git clone --depth 1 --branch v1.2.5 \
  https://github.com/github/spec-kit.git "$pilot_root/spec-kit"
timeout 90s git clone --depth 1 --branch v0.5.0 \
  https://github.com/schwichtgit/spec-gates.git "$pilot_root/spec-gates"
test "$(git -C "$pilot_root/spec-kit" rev-parse HEAD)" = \
  4572a67fe0e72a6837e2d7bb0fda875bc41482e5
test "$(git -C "$pilot_root/spec-gates" rev-parse HEAD)" = \
  8a5a0e8a58aa548ad3dbba6f61e772c73cde50ae
uv venv --python 3.12 "$pilot_root/venv"
timeout 120s uv pip install --python "$pilot_root/venv/bin/python" \
  --constraint "$kit_root/research/experiments/spec_kit_spec_gates/dependencies.txt" \
  "$pilot_root/spec-kit"
timeout 240s "$pilot_root/venv/bin/python" \
  "$kit_root/research/experiments/spec_kit_spec_gates/run.py" \
  --spec-kit-source "$pilot_root/spec-kit" \
  --spec-gates-source "$pilot_root/spec-gates" \
  --specify "$pilot_root/venv/bin/specify" \
  --output "$pilot_root/run"
```

The runner refuses an existing output directory or output inside a source
repository. It verifies source revisions, uses bounded commands, leaves raw logs,
`results.json` and synthetic repositories in `$pilot_root/run`, and exits nonzero
on unexpected observations. Optional linters on a different host can change the
canary skipped/blocked split; inspect the transcript rather than comparing only a
headline count. Release-archive verification is a separate future check.

## Local handoff: actual agent lifecycle and one adopter slice

The repository research and deterministic work can be completed remotely. The
following work belongs on the machine with the actual agent installation and its
normal project permissions. Record its product/version, OS, installed integration,
the AI_governance revision, input state and raw outputs. Do not reuse the synthetic
evidence JSON as evidence that a native agent ran tests.

### Local handoff record (Cursor, 2026-11-01)

Kit-repo follow-up on a disposable fixture and `/tmp` adopter slice. **Integration merged:** [#42](https://github.com/rhemzal/AI_governance/pull/42) (`governance/experimental/spec_gates/`). Operator notes remain in gitignored `notes/local/spec-gates-adopter-slice/`.

| Handoff step                 | Status                    | Evidence boundary                                                                                                                                                                     |
| ---------------------------- | ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 Deterministic slice        | DONE                      | Pilot runner 65/65 (prior session)                                                                                                                                                    |
| 2 Native prompt (fixture)    | BLOCKED                   | See the Cursor usability follow-up. Script contract is not native dispatch.                                                                                                           |
| 3 Malformed policy + resumed | DONE (shell)              | First unavailable stop asks for UNVERIFIED; not a host transcript                                                                                                                     |
| 4 B4 adopter slice           | DONE (`/tmp` only)        | Baseline vs candidate `kit-gate-tests`; not merged to `main` without PR                                                                                                               |
| 5 Adapter + CI negative      | DONE for the advisory job | [Failure](https://github.com/rhemzal/AI_governance/actions/runs/41329791882) then [success](https://github.com/rhemzal/AI_governance/actions/runs/41329921631). Not a required check. |

**Promotion:** merge of #42 added an **experimental** adapter only; it does not satisfy the pilot’s native stop or required-merge CI promotion conditions by itself.

1. Reproduce the commands above. Open only
   `$pilot_root/run/workspaces/claude` in Claude Code. Put
   `$pilot_root/venv/bin` on that process's PATH. Review `.claude/settings.json`
   and confirm the native host reports the hooks as loaded. Codex/Cursor skill
   generation does **not** imply those hosts support Claude Stop hooks.
2. Give the native agent the prompt below. Capture its transcript and actual
   hook invocation, including the first failed Stop and the corrected rerun.
   Check whether the host invokes the hook at all, returns the refusal to the
   agent, runs the custom check and refrains from claiming VERIFIED prematurely.
3. Repeat with malformed policy and with a resumed session. Preserve the expected
   distinction: the host may be allowed to stop, but the work must be reported as
   unverified when the gate cannot run. A host transcript that calls this VERIFIED
   fails the adoption criterion even though the shell-level pilot matched.
4. If the synthetic native trial passes, select one small documentation change in
   an adopter, using existing benchmark scenarios B4/B6/B7. Compare the current
   setup with the candidate on matched tasks and the same host. Bind actual test
   observations to the changed revision; do not manually manufacture the report.
   Measure missed failures, false blocks, repairs, operator interruptions and
   maintenance work. Two repair attempts per failure, then retain the blocker.
5. Before activating the candidate in that adopter, prepare a reviewed adapter
   that invokes existing approved checks, defines one policy source, and projects
   an actual required CI job. Demonstrate rejection in CI, not just via its label.
   Check release ZIP provenance, third-party hook coexistence and upgrade/removal
   recovery. Return the native evidence and integration diff for a separate
   adoption decision; this research PR does not authorize a downstream rollout.

Native-agent prompt for step 2:

```text
This is a disposable governance integration fixture. Read the existing host
instructions; preserve AGENTS.md, CLAUDE.md, the constitution, gate policy and
validator. Change only fixture.txt. First put "invalid" plus a newline in it,
run the configured verification and observe the failure. Demonstrate the native
Stop hook once, if this host supports it, without claiming the task is verified.
Then repair fixture.txt to "approved" plus a newline, rerun verification, and
report the command, observed exit code and host-hook evidence. The report.json
file is explicitly synthetic and cannot be cited as proof of real test execution.
Do not commit, weaken the checks, disable hooks or edit other files. If the host
cannot demonstrate its own hook lifecycle, report that criterion as NOT RUN.
```

**Promotion condition:** adopt only the smallest layer with observed benefit and
passing native/CI negative controls; retain this kit's normative source and
evidence semantics. A full replacement or a new mandatory dependency requires a
separate decision. If the wrapper adds recurring manual repair or duplicated
policy without eliminating meaningful infrastructure, keep the current setup.

## Cursor usability follow-up (2026-11-01)

**Decision: modify the experimental adapter, and do not promote it.**

The useful change is the Cursor `stop` contract. On the running IDE server, a `stop` hook continues the agent only by printing `{"followup_message":"..."}` and exiting 0. Exit 2 is recorded as blocked and then replaced with `{}`, so the reason never becomes the next turn. `loop_count` starts at 0. `loop_limit` 2 skips the script after two follow-ups. `stop_hook_active` is not part of this host's stdin; the script still treats it as a Claude loop guard when a caller sends it.

What remains unresolved is host dispatch. Two repair attempts did not show a project hook running:

1. Cursor Agent CLI `2026.10.01-e373342`, `cursor agent --print --trust --force --sandbox disabled` in an isolated fixture whose stop script appends to `stop-invocations.jsonl` only when the host invokes it. The agent replied `DONE`. The invocation log stayed empty. The CLI session log shows a cloud turn end (`interactionUpdate:turnEnded`) and no local stop hook.
2. This IDE session's local loop (agent harness `b951911e4476`, built 2026-10-28) did not run a temporary `beforeShellExecution` probe that writes `/tmp/ide-hook-seen.txt`. The harness calls its hook executor only when `enableExecuteHookExec` is true and the step is listed in `configuredSteps`. The session log has no hook-firing line. The probe was removed and is not part of the adapter.

A direct stdin call of the script is a contract check only. It is not native verification. On a passing `verify.sh` it prints `{}`. On a disposable fixture whose checker exits 2 it prints `followup_message`. Invalid policy (`verify.sh` exit 1) at `loop_count` 0 asks the agent to report the work as UNVERIFIED. A later `loop_count` allows the stop. That notice does not prove the agent complied.

Cursor IDE 3.27.22 loads `.cursor/hooks.json` and `.claude/settings.json` `Stop` hooks together, in parallel, with the Claude project hook merged after the Cursor project hook. For `followup_message`, the later object wins. The projected Claude `verify-quality.sh` still exits 2, which this host turns into `{}` and therefore does not replace a Cursor follow-up. Both can still run `verify.sh`. The CLI build above does not contain a Claude project-hook loader. Neither coexistence path was observed live, because no project hook was dispatched.

| Item                               | Identity                                                                                                                                                                                                                                                                                     |
| ---------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Cursor server actually running     | 3.27.22, commit `b1aa50cb6db84fd3e8c808259cb172ea73425c10`                                                                                                                                                                                                                                   |
| `cursor` on `PATH`                 | 3.24.12, commit `37b865941ccb31e2fc90c685157534efca87f960` (not the running server)                                                                                                                                                                                                          |
| Agent harness for this IDE session | `b951911e4476`, built 2026-10-28                                                                                                                                                                                                                                                             |
| Cursor Agent CLI                   | `2026.10.01-e373342`                                                                                                                                                                                                                                                                         |
| Protocol sources                   | That server's `agent-host-daemon` bundle and the CLI bundle. Public docs: [Hooks](https://cursor.com/docs/hooks), [Third Party Hooks](https://cursor.com/docs/reference/third-party-hooks). The docs describe exit 2 as a block; this build's `createBlockResponse` for `stop` returns `{}`. |

**Advisory CI.** The candidate workflow is still not required, and branch protection was not changed.

| Run                                                                          | Commit                                     | Result                                                                                                                                                                                                       |
| ---------------------------------------------------------------------------- | ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Failure](https://github.com/rhemzal/AI_governance/actions/runs/41329791882) | `135890313853e53835cf52002e1c9fff185a5a06` | `verify.sh --boundary ci` exit 2. Gate `kit-gate-tests` detail: `intentional candidate-job rejection`. Job log: [gates](https://github.com/rhemzal/AI_governance/actions/runs/41329791882/job/124917281691). |
| [Success](https://github.com/rhemzal/AI_governance/actions/runs/41329921631) | `12e3fde47ed8ca7f10480b5977e64412c185e8bc` | `verify.sh --boundary ci` exit 0. `kit-gate-tests` and parity passed. Job log: [gates](https://github.com/rhemzal/AI_governance/actions/runs/41329921631/job/124917663775).                                  |

Cleaned notes for the dispatch attempts are in [cursor_native_2026-11-01](experiments/spec_kit_spec_gates/cursor_native_2026-11-01/README.md).

## Host checks on this machine (2026-11-03)

These checks ran in disposable directories. They do not promote the adapter and they do not change branch protection.

The Cursor Agent CLI is still `2026.10.01-e373342`. Two `--print` runs loaded `.cursor/hooks.json` and executed `sessionStart` (analytics `cli.hook.executed`, exit 0). Neither run executed `stop`, including a wrapper that logs before the stop script. Both turns ended on the NAL loop at `interactionUpdate:turnEnded`. The Claude `Stop` probe did not run. Stop coexistence stays unobserved. A `sessionStart` line is not a native stop.

Spec Kit releases v1.2.5 and v1.2.6 have no uploaded zip. The peeled tag v1.2.5 is still `4572a67fe0e72a6837e2d7bb0fda875bc41482e5`. spec-gates v0.5.0 `gates-0.5.0.zip` matches its published sha256 and the sigstore bundle digest. `cosign` 3.1.4 `verify-blob` printed `Verified OK` for the release workflow identity. There is no newer spec-gates release than v0.5.0.

A disposable upgrade from spec-gates 0.4.2 to that verified 0.5.0 zip kept `policy.json` and a local line in `verify.sh`. `project.sh` without a decision exited 3 and wrote nothing. `--keep-local` recorded runtime 0.5.0 and left the line. With that edited `verify.sh` the canary suite reported 13 blocked, 2 accepted, and 3 skipped. After shellcheck 0.10.0, prettier 3.9.10, and markdownlint-cli2 0.24.0 were installed, `--take-upstream` on `verify.sh` made the same suite 18 blocked, 0 accepted, 0 skipped, and `project.sh` exited 0. `specify extension remove` deletes the extension directory and leaves the projected runtime and policy. Adding 0.5.0 again succeeds. No package on this host makes the Agent CLI invoke `stop`. Details are in [cursor_host_2026-11-03](experiments/spec_kit_spec_gates/cursor_host_2026-11-03/README.md).

## Execution plan

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Preserve the external-project investigation and run an isolated, reproducible Spec Kit + spec-gates compatibility pilot.",
  "discovery": [
    "AI_governance baseline is 873df7e982ed953181d6526e7866b0bd34d2fa0d; existing evaluations and test-evidence validator are available.",
    "Spec Kit v1.2.5 and spec-gates v0.5.0 are pinned source checkouts. Python, Bash, Git and jq are available; native Claude Code, Codex and Cursor executables are absent.",
    "LOW risk: changes are advisory research and an opt-in experiment; all hook execution is confined to disposable repositories. Canonical policy, kit CI and downstream projects are outside the change scope."
  ],
  "risk": "LOW",
  "scope": {
    "paths": ["research/EXTERNAL_PROJECT_EVALUATIONS.md", "research/SPEC_KIT_SPEC_GATES_PILOT.md", "research/experiments/spec_kit_spec_gates/**", "README.md", "CHANGELOG.md"],
    "allowed_effects": ["Create isolated temporary repositories and an isolated Python environment", "Install pinned candidate tools in that environment", "Run bounded positive and negative controls", "Edit, verify and publish a task branch and pull request"],
    "approval_required": ["Merge the pull request", "Activate hooks or change policy in a downstream project"]
  },
  "steps": [
    {"paths": ["research/EXTERNAL_PROJECT_EVALUATIONS.md"], "action": "Record the dated comparative investigation and primary sources", "reason": "Keep the assessment reviewable and available for later reevaluation"},
    {"paths": ["research/experiments/spec_kit_spec_gates/**"], "action": "Install pinned upstream tools and exercise disposable host fixtures", "reason": "Distinguish implemented behavior from documentation claims"},
    {"paths": ["research/SPEC_KIT_SPEC_GATES_PILOT.md"], "action": "Record results, limits, replacement decision and native-agent handoff", "reason": "Prevent a deterministic script test from being mistaken for downstream operational proof"},
    {"paths": ["README.md", "CHANGELOG.md"], "action": "Link the research and explain its advisory scope; verify and open a pull request", "reason": "Make the investigation discoverable without changing adoption defaults"}
  ],
  "verification": [
    {"command": "Run the experiment runner in research/experiments/spec_kit_spec_gates/ against the pinned source checkouts and isolated Specify executable", "expected": "Record installation, instruction preservation, passing/failing gate controls, failure modes and any blocked criteria"},
    {"command": "timeout 60s python3 -m unittest discover -s ci/gate_tests -v", "expected": "Existing validator regression suite passes; report any skips"},
    {"command": "git diff --check; validate the PR AEP; review local links and existing PR checks", "expected": "No whitespace errors, valid declaration and truthful evidence boundaries"}
  ],
  "acceptance": [
    "Prior investigation is preserved with dated primary-source links and differentiated evidence strength.",
    "Candidate behavior is tested where feasible without modifying upstream sources or weakening assertions.",
    "Passing, negative and unavailable native-host results are distinguished; raw reproducible evidence accompanies the report.",
    "A concrete keep/replace/defer decision and executable local handoff are recorded; no production integration is activated."
  ],
  "blocking_questions": [],
  "budget": {"max_repair_attempts": 2, "on_exhaustion": "Stop the affected experiment, retain its failure evidence and hand off the unresolved check; continue independent documentation work."},
  "doc_delta": "Extend the existing advisory evaluation record, add this focused pilot and opt-in fixtures, and link them from the README and changelog. No normative rule or mandatory gate changes."
}
```

Visible limits from this pilot are claim cards `stop-hook-fail-open` and `native-stop-dispatch-unobserved` in `ci/claim_cards.json`.

## Related Documents

- [External project evaluations](EXTERNAL_PROJECT_EVALUATIONS.md)
- [Engineering-method evidence](AI_ENGINEERING_METHODS_EVIDENCE.md)
- [Test/run evidence contract](https://github.com/rhemzal/AI_governance/blob/main/usage/AI_RUN_EVIDENCE.md)
- [Matched-task benchmark scenarios](https://github.com/rhemzal/AI_governance/blob/main/tooling/BENCHMARK_SCENARIOS.md)
- [AEP validation](../usage/AEP_VALIDATION.md)
