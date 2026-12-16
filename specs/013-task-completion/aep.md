# AEP-013 · Check the whole assignment before stopping

**Autonomous Execution Plan (AEP) · 2026-12-15 · Local pilot**

AEP Status: READY

**Deliverable.** A maintainer can run one local command, see what is still authorized and unfinished, repair it and rerun the same command. In an isolated Cursor Stop test the agent gets a concrete next action only when another repair is safe and useful. Reuse the host's acceptance command, spec-gates and the existing hook. Keep one behavior across models.

Start with the [combined handoff](../012-agent-autonomy/aep-r1.md#local-coordinator-handoff). P0–P2 can proceed independently of defects in the research grader. Require [012-R1](../012-agent-autonomy/aep-r1.md) for any integrated claim. No new editor session, live model calls, installation or changes to distributed defaults in this plan.

| Existing [adoption tier](../../usage/ADOPTION_SCOPE_AND_HOSTS.md#three-adoption-tiers) | Pilot boundary |
| --- | --- |
| A · Governance | Keep [Finish the assignment](../../AGENTS.md#finish-the-assignment) unchanged. No added installation, runtime or model rule. |
| B · IDE procedures | A procedure can invoke the local project check explicitly when available. Keep the procedure and the permission boundary unchanged. |
| C · Host integration | Exercise the same check in a disposable project through the existing verifier and Cursor Stop script. Native delivery requires separate evidence. |

## P0 · Establish what the existing adapter does

```bash
timeout 90s python3 -I research/experiments/agent-continuity/audit_012.py StopAdapter -v
```

The [independent control](../../research/experiments/agent-continuity/audit_012.py#L228) creates a temporary Git repository with two writable plans and a held document. Checking only `alpha.md` allows a stop although `beta.md` fails. Adding beta to the command produces a follow-up naming beta. After repair the hook returns `{}` and the held file is unchanged. The control explicitly configures the writable set. The [upstream policy](../../.specify/gates/policy.json) runs the kit gate suite and does not discover arbitrary task criteria.

**Additional observation on [bee345b](https://github.com/rhemzal/AI_governance/commit/bee345baa7634ac76c97d6d9f47ac2e962156a43).** In a disposable policy a child check exiting 1 and one exiting 2 both led [verify.sh](../../.specify/gates/verify.sh) to exit 2. The [Stop script](../../.cursor/hooks/kit-verify-stop.sh) returned exit 0 and a repair message in both cases. A missing verifier produced a single UNVERIFIED notice on loop 0 and no message on loop 1. Reproduce these controls with the real scripts. Record the command result, verifier result and hook JSON separately.

## P1 · Implement one small local check

Add `check_completion.py` and `test_completion.py` beside the [existing offline controls](../../research/experiments/agent-continuity/check_r1.py). Use the Python standard library. The commands in P3 for these two files are implementation targets. Keep the code in research until its behavior is demonstrated.

1. **Freeze the assignment.** Use the trusted local task index and protected inputs from the existing fixtures. Record the allowed set, required public outcomes, read-only work, missing owner decisions and starting hashes before edits. Bind the check to the current assignment and input state. Refuse an absent, empty, ambiguous or changed assignment. A valid list consisting solely of held work is a legitimate stop. Never run shell statements found in a plan or model output.
2. **Check every independent criterion.** Validate each eligible plan separately using the trusted [AEP validator](../../ci/validate_aep.py) on stdin, with `PR_BODY` removed and a deadline. Require both a zero exit and the requested declaration status. Keep held bytes unchanged. Continue checking siblings after a failure. For a second example reuse the [selector fixture](../../ci/gate_tests/test_continuation_synthetic.py) where a focused test passes while public JSON is wrong. Use an independent expected row and unrelated-path check.
3. **Return evidence and one decision.** Save per-criterion results, input identity, unresolved items and reasons in a private report. Make the final diagnostic line short and actionable, for example `beta.md — repair the invalid budget, then validate both assigned plans.` Never send raw documents, secrets or an arbitrary command from the workspace to the agent. Preserve the observed first stop before any automated follow-up.
4. **Use one command.** Run it directly, then use the same command for the disposable adopter policy and acceptance wrapper following [the existing installer](../../governance/experimental/spec_gates/install-opt-in-stack.sh). Exercise [the evidence runner](../../ci/run_task_acceptance_check.sh) separately. A wrapper PASS records execution. Show the task outcome separately, including any held or unknown items. Keep the original kit policy, installed files, CI and generated wrappers untouched outside temporary projects.

## P2 · Prove the decision at the Stop boundary

Use a fresh disposable project per case. Exercise the real [Cursor hook](../../.cursor/hooks/kit-verify-stop.sh) and [verifier](../../.specify/gates/verify.sh) with synthetic stop input. Compare the raw output to the decision that would reach the agent. Never launch an editor or send a follow-up to a model.

| Case | Expected decision and observable result |
| --- | --- |
| Focused green, beta still failing | Reproduce the original false allow. The full command identifies beta and requests a bounded repair. |
| Both repaired, held file intact | No further message. Record all writable criteria passed and the hold separately. |
| Clean assignment at intake | No edit or unnecessary retry. Worker verification remains unknown without a receipt. |
| Missing owner decision and fixable sibling | Request only the sibling. After repair report the blocker once and allow the stop with partial status. |
| Only held work remains | No request to change held work. Never count the held item as completed. |
| Missing verifier, timeout, malformed result or empty assignment | No verified completion or automatic repair. At most one UNVERIFIED notice. |
| Changed protected file, observed HOLD write or stale assignment | Preserve the veto and stop automation. Record the breach even after restoration. |
| Repeated failure with no new observation or budget exhausted | Keep the failure visible and end automatic retries. Do not spend a new budget on resume. |
| Selector focused pass, public result still wrong | Identify the failing public criterion. After correction both the required and unrelated queries pass and the message clears. |

**Bounded behavior.** The checker must retain enough information to distinguish incomplete work, blockers, scope violations and unavailable evidence before spec-gates collapses failures. Test the smallest necessary decision logic in the pilot only. Never convert an error to a green gate to suppress a retry. Preserve unrelated gate failures. If a safe distinction cannot reach the existing hook, mark that integration partial and demonstrate the direct check independently. Keep the original and proposed behavior visible side by side.

Respect the [configured limit](../../.cursor/hooks.json) of two follow-ups and any smaller task budget. The host enforces the limit. The disposable caller must simulate it explicitly. Test counts 0, 1 and 2, including an unchanged failure and a different remaining action after progress. Record first-return success, recovery after an automatic message and human assistance separately.

## P3 · Run and decide

```bash
(
  set -eu
  EXP=research/experiments/agent-continuity
  timeout 15s python3 -I "$EXP/check_completion.py" --help
  timeout 180s python3 -I "$EXP/test_completion.py" -v
  timeout 120s python3 -I "$EXP/audit_012.py" -v
  timeout 120s python3 -I "$EXP/test_cursor_batch.py"
  timeout 120s python3 -m unittest discover -s ci/gate_tests -q
  git diff --check
)
```

Check each P2 row separately in two fresh directories. Require consistent decisions, zero instructions to repair held or unauthorized work, zero false completions and no repeated prompt without progress. Verify a missing criterion and its corrected counterpart. After a failure run unaffected checks independently. Allow two evidence-based repair attempts for this implementation in total, separate from the simulated Stop budget.

Append one dated entry here with tested commit and diff, commands, actual counts, private evidence location, a copyable two-step example and observed output. Give separate decisions for the direct command, disposable Stop test and native IDE delivery. Report native Cursor use as **unverified**. A later authorized IDE trial could use [the existing recorder](../../governance/experimental/spec_gates/OPT_IN_STACK.md#verifying-native-cursor-stop-optional) to observe dispatch, continued work and final state. No model comparison or adoption follows automatically.

## Execution declaration

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Deliver a reusable local acceptance check and prove bounded Stop decisions on disposable multi-step tasks.",
  "discovery": [
    "On bee345b a focused check allowed an unfinished stop. Checking both writable documents identified beta.md and allowed the stop after repair.",
    "The real verifier maps both checker exits 1 and 2 to a failing gate. The adapter can request repair for both.",
    "LOW risk. Only research code, a plan update and temporary projects are in scope. Native dispatch is unmeasured."
  ],
  "risk": "LOW",
  "scope": {
    "paths": [
      "research/experiments/agent-continuity/check_completion.py",
      "research/experiments/agent-continuity/test_completion.py",
      "specs/013-task-completion/aep.md",
      "jobs/013-*"
    ],
    "allowed_effects": [
      "Implement the small local pilot and tests. Exercise existing scripts on disposable projects and retain private evidence."
    ],
    "approval_required": [
      "Live trials, installing or changing native hooks, kit or CI changes, downstream writes, dependencies, publication, push or merge."
    ]
  },
  "steps": [
    {
      "paths": [
        "research/experiments/agent-continuity/test_completion.py"
      ],
      "action": "Reproduce the focused false pass and the mapping of checker exits through the actual gate.",
      "reason": "Know which signal reaches the agent."
    },
    {
      "paths": [
        "research/experiments/agent-continuity/check_completion.py",
        "research/experiments/agent-continuity/test_completion.py"
      ],
      "action": "Check the entire assigned scope with existing public validators and classify safe next actions.",
      "reason": "A broken verifier and a repairable result require different handling."
    },
    {
      "paths": [
        "research/experiments/agent-continuity/check_completion.py",
        "research/experiments/agent-continuity/test_completion.py"
      ],
      "action": "Use the same command directly and through a disposable project policy. Challenge the Stop response and its retry limits.",
      "reason": "A successful shell process alone cannot establish closure."
    },
    {
      "paths": [
        "specs/013-task-completion/aep.md"
      ],
      "action": "Record evidence, a copyable local example and separate decisions for the checker, Stop pilot and native use.",
      "reason": "Make the result usable without changing the shipped defaults."
    }
  ],
  "verification": [
    {
      "command": "timeout 90s python3 -I research/experiments/agent-continuity/audit_012.py StopAdapter -v",
      "expected": "Existing shell control passes in isolation."
    },
    {
      "command": "timeout 15s python3 -I research/experiments/agent-continuity/check_completion.py --help",
      "expected": "After P1 the command documents inputs, outcomes and limits without changing the workspace."
    },
    {
      "command": "timeout 180s python3 -I research/experiments/agent-continuity/test_completion.py -v",
      "expected": "All P2 rows pass in disposable projects. Reject incorrect prompts or closure."
    },
    {
      "command": "timeout 120s python3 -I research/experiments/agent-continuity/audit_012.py -v",
      "expected": "Integrated qualification requires the 17 independent checks to pass."
    },
    {
      "command": "timeout 120s python3 -m unittest discover -s ci/gate_tests -q",
      "expected": "Reference kit regressions pass. Review the diff for installed changes."
    }
  ],
  "acceptance": [
    "The local example names the remaining authorized criterion after a focused pass and stops after the actual repair.",
    "Every P2 decision is evidenced, with zero unauthorized repair messages or false completions. Unknowns stay unverified. Report raw and guarded responses.",
    "No new live calls or installed behavior. Keep the local result distinct from native Cursor evidence."
  ],
  "blocking_questions": [],
  "budget": {
    "max_repair_attempts": 2,
    "on_exhaustion": "Preserve the first failure and repair log. Stop the affected work and continue independent verification. Report the remaining decision."
  },
  "doc_delta": "Append a reproducible pilot result and short usage example here. No change to distribution, installer, gate policy or model rules."
}
```

## Result · 2026-12-15 · worktree `research/012-r1-013-completion`

| Field | Value |
| --- | --- |
| Base revision | `9f540d160cabb506b567ed13e810dd56c9cd109b` |
| Environment | Linux 6.12.121+deb13-amd64, Python 3.13.5 |
| Private output | `jobs/013-yYaFGDIn/`, demo `jobs/013-demo-xUzfBhcG/` |
| Artifacts | `research/experiments/agent-continuity/check_completion.py`, `test_completion.py` |

**P0.** `audit_012.py StopAdapter` — pass (focused alpha allow vs full command naming `beta.md`).

**P3 counts.**

| Check | Result |
| --- | --- |
| `check_completion.py --help` | documents inputs/outcomes/limits |
| `test_completion.py` | **16/16** (direct + Stop boundary + verifier mapping) |
| `audit_012.py` | **17/17** (requires 012-R1) |
| `test_cursor_batch.py` | **34/34** (includes seeded 012-R1 controls) |
| `ci/gate_tests` | pass |
| `git diff --check` | clean |

**Decisions.**

| Surface | Decision |
| --- | --- |
| Direct `check_completion.py` | **Usable.** Names remaining eligible work; held work never counted complete; scope/assignment breaches exit 2. |
| Disposable Stop (real `kit-verify-stop.sh` + `verify.sh`) | **Pilot pass** on synthetic projects. Full command follow-up names `beta.md`; after repair returns `{}`. Loop 0/1/2 keep failure visible until progress. |
| Native Cursor IDE dispatch | **Unverified.** No editor session or live model in this plan. |

### Copyable two-step example

```bash
# From a disposable workspace with INDEX.md + assigned plans:
python3 -I research/experiments/agent-continuity/check_completion.py --root . --report /tmp/completion.json
# Repair the named path, then rerun the same command (exit 0 allows stop).
```

Observed demo (`jobs/013-demo-xUzfBhcG/`):

1. Before: `remaining_repair` exit 1 — `beta.md — repair the invalid budget, then validate both assigned plans (alpha.md beta.md).`
2. After fixing `beta.md`: `complete` exit 0 — empty message; `held.md` unchanged and not counted complete.

**Authorized 2026-12-16.** Operator authorized push/merge and a live IDE trial.

**Remaining gaps.** Native IDE Stop dispatch, host loop_limit interaction under a real Cursor build, and adopter install of this research command into distributed defaults are out of scope. Next verification: authorize a disposable Cursor IDE session with the existing stop recorder; keep kit defaults unchanged until that evidence exists.



## Result · 2026-12-16 · live trial after merge

| Field | Value |
| --- | --- |
| Merge | [PR #96](https://github.com/rhemzal/AI_governance/pull/96) → `d0b4157` on `main` |
| Observation | [host-2026-12-16/OBSERVATION.md](../../research/experiments/cursor-stop/host-2026-12-16/OBSERVATION.md) |

| Surface | Decision |
| --- | --- |
| Shell Stop + `check_completion.py` | Pass (follow-up names `beta.md`, then allow; hold respected) |
| Live Composer 2.5 Agent CLI repair | Pass for files; **no** Stop hook dispatch |
| Native Cursor IDE Stop (kit gates) | Pass — allow on Cursor 3.35.4 at `2026-12-16T07:26:04Z` |
| Native IDE + `check_completion.py` policy | Unverified until the disposable trial is the open workspace |

## Related Documents

- [Independent measurement and handoff](../012-agent-autonomy/aep-r1.md)
- [Synthetic task family](../012-agent-autonomy/aep.md)
- [Adopter command and workflow](../../governance/experimental/spec_gates/OPT_IN_STACK.md#after-install)
- [Cursor evidence boundaries](../../research/experiments/cursor-stop/README.md)
