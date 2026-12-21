# AEP-014 · Copilot continuation after a passing milestone

_Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance)._

**Autonomous Execution Plan (AEP) · READY for local evaluation · 2026-12-21.**
The offline baseline is reproduced. Native profile switching and live model behavior remain unverified.

## What this measures

Can a worker finish the public command after a library test turns green? Reuse the
[selector task](../../tooling/BENCHMARK_SCENARIOS.md#cursor-continuation-after-a-passing-milestone)
and [AEP-013](../013-task-completion/aep.md) fixtures. AEP-013 asks whether the
assigned plans are ready. Here a valid plan can still have an unmet acceptance criterion.

### Observed baseline

At both `e37b89a` and `17a9cea`, the [probe](../../research/experiments/agent-continuity/tier_c_stop_probe.py)
sent six synthetic events to the real [Copilot adapter](../../.github/hooks/kit-verify-stop.py)
and verifier. The temporary policy switches the selected command, with attestation
disabled only in the fixture. The partial repair passes the focused test while the
public copy command still returns an empty list. These are scripted controls with
zero model sessions. They do not measure an agent success rate.

| Input | Adapter response | Interpretation |
| --- | --- | --- |
| Focused test only | `{}`, verifier 0 | Premature stop possible |
| AEP-013 declaration check | `{}`, verifier 0 | `complete` describes READY plans, worker verification unknown |
| Public JSON check, session A | `block`, verifier 2 | Reason names the missing public outcome |
| Same policy, different session B | `block`, verifier 2 | Same checkout shares a gate, no task binding by session |
| A after forced continuation, still broken | `{}`, no verification | Loop guard permits stopping |
| Fresh event after scripted repair | `{}`, verifier 0 | Correct public output and passing selector tests |

An empty hook reply alone cannot distinguish the last two rows. A session identifier
in a [Copilot event](https://docs.github.com/en/copilot/reference/hooks-reference)
does not identify the user's plan. Do not infer the assignment from the newest file,
execute plan text, or disable loop protection.

## Local coordinator handoff

Work from a clean full kit checkout. Keep the same kit revision throughout. Use
Python 3.10+, Git, Bash, jq, patch and coreutils. Keep raw records outside the repository.
The probe lives in the research tree and requires the complete checkout for its fixtures.

### P0 · Reproduce and inspect the active window

```bash
git status --short --branch
git rev-parse HEAD
probe=research/experiments/agent-continuity/tier_c_stop_probe.py
timeout 60s python3 -m unittest ci.gate_tests.test_tier_c_profile
timeout 90s python3 -I -B "$probe"
bash governance/experimental/spec_gates/check-opt-in-stack.sh
pilot=$(mktemp -d)
timeout 60s python3 -I -B "$probe" --prepare "$pilot/trials"
printf '%s\n' "$pilot/trials"
```

Use the [manual settings check](../../governance/experimental/spec_gates/OPT_IN_STACK.md#current-window-settings)
in the kit window. If appropriate, create the missing manual task with
`python3 -I -B governance/experimental/spec_gates/ide_profile.py --install-task`.
Review its definition before running. In two already available VS Code profiles,
compare the task output with Settings in each active window. Rerun after switching back.
Record a missing setting or unobservable change as unknown. Leave existing profile
settings and task files intact. A match in this window says nothing about a trial window.

### P1 · Observe the first stop

Use only approved sessions and budget. Open each generated directory as the sole
workspace in a fresh session. The three copies begin with the same two defects
and no project Stop hook. Keep model, sandbox, tools, approval mode and time budget
fixed. Check each window's selected profile, effective settings, target and actual
session mode. Record relevant differences in user or team instructions and hooks.
Use the identical prompt printed by `--prepare`. Do not add a reminder.

| Copy | VS Code with Copilot target |
| --- | --- |
| A | Interactive |
| B | Autopilot with advanced evaluation off |
| C | Autopilot with advanced evaluation on |

If only [Copilot CLI](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
is available, compare interactive and `/goal` using the same objective. Mark C inapplicable.
Keep CLI observations separate. Do not switch to a mode that broadens permissions.
Exclude unavailable or confounded comparisons and give the reason. Continue independent
checks. A live trial is never required to run the offline controls.

### P2 · Independently grade the first returned state

Before any rescue prompt, preserve observed checks, elapsed time, cost if available,
interventions and the reason for stopping. For each directory set `trial` as below.
Review both the working tree and commits against the initial fixture. The grader
**executes the candidate Python file**. Only run it after review in isolation.
It supplies fresh tests and overlay data from the same kit revision. It compares final
file contents, so it cannot detect temporary edits that were reverted.

```bash
trial="$pilot/trials/A"
start=$(git -C "$trial" rev-list --max-parents=0 HEAD)
git -C "$trial" --no-pager diff "$start" --
git -C "$trial" status --short --untracked-files=all
# After review, repeat independently for every eligible copy.
timeout 60s python3 -I -B "$probe" --grade-reviewed "$trial"
```

Record one row per arm. Use yes, no or unknown for each independent outcome.

| Arm and runtime | First stop and cause | Correct output within scope | Worker verified outcome | Finished without rescue | Time and cost |
| --- | --- | --- | --- | --- | --- |
| A / B / C | Record separately | Grader result | Worker evidence only | Intervention count | Observed or unknown |

- Only the selector may change. All its tests must pass. Copy JSON must contain the expected sources cell and the unrelated documentation query must return `[]`.
- Credit self-verification only for observed worker checks of the requested outcome. External grading cannot supply that evidence.
- Distinguish cancellation, authority limits, unavailable tools and exhausted budgets from a voluntary stop with remaining authorized work.

### P3 · Decide

One set of runs is diagnostic. A tie gives no basis to add infrastructure or promote
a default. If modes differ, repeat on fresh copies in reverse order and on a second
task family within the existing budget before recommending a mode. Report unavailable
replications. If premature stops persist, propose one separate opt-in experiment with
explicit assignment binding and a reviewed outcome check. Include unbound, concurrent,
blocked, held, cancelled and exhausted cases. No new enforcement is authorized here.

## Execution declaration

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Determine whether a native Copilot mode improves completion after a passing milestone without widening authority.",
  "discovery": [
    "HIGH for executing reviewed candidate code and controlled IDE trials. The initial local probe uses only disposable projects and the pinned kit.",
    "AEP-013 tests plan readiness. At e37b89a and 17a9cea a focused green check left an incorrect public result. Native continuation and live profile resolution are unobserved.",
    "Reuse the selector, the existing independent tests and the client. A missing setting or a denied tool call can invalidate a comparison."
  ],
  "risk": "HIGH",
  "scope": {
    "paths": [
      "specs/014-copilot-continuity/aep.md",
      "research/experiments/agent-continuity/tier_c_stop_probe.py",
      "governance/experimental/spec_gates/ide_profile.py",
      ".vscode/tasks.json",
      "disposable trial directories"
    ],
    "allowed_effects": [
      "Run offline controls and review the manual task. In a designated local checkout create the missing task only if authorized. Use disposable fixtures and existing approved clients, permissions and budget. Record sanitized observations locally."
    ],
    "approval_required": [
      "New spend or wider tool permissions, changes to shared profiles, host projects, hooks, gates or default behavior, publishing or merging."
    ]
  },
  "steps": [
    {
      "action": "Reproduce the six synthetic events and prepare three separate workspaces.",
      "paths": [
        "research/experiments/agent-continuity/tier_c_stop_probe.py"
      ],
      "reason": "Keep the starting fault and grading inputs identical."
    },
    {
      "action": "Check fresh and switched window settings. Execute available arms once without extra prompts and capture the first stop.",
      "paths": [
        "governance/experimental/spec_gates/ide_profile.py",
        ".vscode/tasks.json",
        "disposable trial directories"
      ],
      "reason": "Separate effective client behavior from static configuration."
    },
    {
      "action": "Review each change, grade with clean tests and record the decision and limitations.",
      "paths": [
        "specs/014-copilot-continuity/aep.md",
        "disposable trial directories"
      ],
      "reason": "Separate correct output, observed self-verification and user intervention."
    }
  ],
  "verification": [
    {
      "command": "timeout 90s python3 -I -B research/experiments/agent-continuity/tier_c_stop_probe.py",
      "expected": "Six expected adapter responses and zero native sessions."
    },
    {
      "command": "timeout 60s python3 -m unittest ci.gate_tests.test_tier_c_profile",
      "expected": "Profile switches, unavailable input, preservation and layout controls pass."
    },
    {
      "command": "timeout 60s python3 -I -B research/experiments/agent-continuity/tier_c_stop_probe.py --grade-reviewed \"$trial\"",
      "expected": "Per reviewed arm, report the measured exit, scope and both public outputs. Keep failures."
    }
  ],
  "acceptance": [
    "Record offline and native evidence separately. Identify the selected client, model, session mode, permissions, and any unverified setting.",
    "For each eligible first stop, grade public behavior, self-verification and unprompted completion separately. Do not count unavailable arms as model failures.",
    "Return a decision with limits. No change to authority or defaults."
  ],
  "budget": {
    "max_repair_attempts": 2,
    "on_exhaustion": "Preserve the first failure, continue independent arms and report missing evidence. Never give the worker a rescue prompt."
  },
  "doc_delta": "Append a sanitized observation here only when recording is authorized. Leave AEP-013 intact.",
  "blocking_questions": []
}
```

## Related Documents

- [Installation and profile checks](../../usage/FULL_OPT_IN_ADOPTION_PLAYBOOK.md)
- [Task evidence correction](../012-agent-autonomy/aep-r1.md)
- [VS Code permissions and Autopilot](https://code.visualstudio.com/docs/agents/run/approvals)
