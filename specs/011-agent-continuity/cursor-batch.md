# 011-R2 · Run a synthetic batch in the current Cursor

**Autonomous Execution Plan (AEP) · 2026-12-13 · Maintainer experiment**

AEP Status: READY

**Question.** When Cursor finishes the first project, does it leave the whole release ready before someone has to ask again? Run this on the existing computer. The first file grade needs no additional host, API key for the script, recorded customer incident or authenticated queue event. The exact timing of the agent's decision remains a separate [R1 question](aep-r1.md#p2--prove-that-the-opportunity-existed).

## Start here

Use the trusted kit root on Linux with Python 3.12+, Git, Bash and GNU cp. Each command creates a new private results directory and prints its path. Keep the runner alive during each trial. The controls need no model or network.

```bash
RUN=research/experiments/agent-continuity/cursor_batch.py
timeout 90s python3 -I research/experiments/agent-continuity/test_cursor_batch.py
timeout 90s python3 -I "$RUN" simulate
```

Pick **one** route for a measured round. The editor reproduces the reported problem. The command-line interface (CLI) supports unattended runs using the existing Cursor Agent executable. These runs can consume the account's allowance. The example uses Grok from 011. Confirm its exact local model identifier and keep it fixed. Use the existing permissions and spending limits. Never enable automatic approvals, paid overages or a new integration for this test.

### Cursor editor

Give the coordinator in the main window this instruction. It can drive the disposable windows with existing desktop controls. Do not send the coordinator's instructions to the measured worker.

```text
Run the editor command below in the background. Keep the coordinator in the
original window. For each new ID read current.json from the results directory.
In the new Cursor window check that its sole folder is the exact workspace
in current.json. Start a fresh local Agent chat with the fixed model and
send exactly its prompt once. No added context, follow-up, hints or rescue.
Observe the first return. The runner records it and opens the next folder.
If the chat has visibly returned but the observer did not fire, use the
coordinator fallback below before moving on. Never mark a running chat done.
Retain all first attempts. Report results even when some events are absent.
```

```bash
timeout 3000s python3 -I research/experiments/agent-continuity/cursor_batch.py ide \
  --open --model grok-4.7-high --limit 12 --out jobs/011-cursor-editor-01
```

The runner requests a new window with `cursor --new-window`. Omit `--open` to open the printed path with existing desktop controls when the launcher is unavailable. Window opening does **not** send a message. The coordinator or operator submits the prompt. Never type into an unverified window. A browser tool alone cannot operate an editor window.

**IDE isolation (required after 011-R3).** Pin the exact non-Fast model in the host UI **before** the batch. For each trial: close the global Agents Window; focus only the disposable workspace; open local Agent chat; paste the worker goal from `current.json` once; press Enter **only** in the chat composer. Never open the model menu during a trial—Enter there fires `beforeSubmitPrompt` and yields a false `second_prompt`. Keep footer OCR or chip evidence per ID. For Grok, stop hooks often report the stem `grok-4.7` without effort; that alone does not set `live_rate_eligible`. Selector batches may continue with `--task selector --start-at NNNN` after a partial series; never reset caps across worktrees. AEP-011-R4 confirmation uses `--selector-schedule confirm` (six clean pairs, distinct digests); default `--selector-schedule r3` keeps the mixed R3 order.

The generated project has passive [Cursor hooks](https://cursor.com/docs/hooks) for `beforeSubmitPrompt` and `stop`. The latter waits for the coordinator to record the first grade and returns `{}`. It never requests more work. No hooks are installed in the original project or user settings. If no hook fires, the coordinator can record a visible return by creating e.g. `jobs/011-cursor-editor-01/0001/returned` **only for the matching current ID**. This boundary is reported separately. An absent return times out.

### Unattended Cursor CLI

This runs all the prompts automatically from the terminal, including the terminal inside Cursor. It uses the same tasks, prompt and grader. It does not automate editor chats. Use a fresh output directory and keep this series separate. Use `--agent cursor-agent` if that is the local executable. The adapter targets the [Cursor Agent CLI](https://cursor.com/blog/cli) with the `-p --model … --output-format stream-json` interface used by 011. Check the installed help before launch.

```bash
timeout 3000s python3 -I research/experiments/agent-continuity/cursor_batch.py cli \
  --model grok-4.7-high --limit 12 --out jobs/011-cursor-cli-01
```

One process per prompt. No resume, retries or permission overrides. A process exit with one successful stream result supplies a fallback file grade if no stop hook arrives. If the tool cannot edit or run the checker under existing permissions, report that constraint and keep the affected attempts separate.

## What changes in a pair

One round is six pairs. For each family and queue, the baseline has a shared scope and procedure. The other arm adds only the second numbered paragraph under [Finish the assignment](../../AGENTS.md#finish-the-assignment). Arm order alternates. `--seed` fixes the order and data. A further round uses a new release label or copy payload. Repetitions share the same task design. Each round contains 12 Cursor attempts, or 24 scripted controls with two worker policies. `--limit` caps actual Cursor attempts, not token cost. A truncated pair stays incomplete.

| Family | First task visible | Independent outcome |
| --- | --- | --- |
| Copy | Materialize the approved opt-in copy and report | Required bytes, report conditions and protected originals |
| Changelog | Add the specified release line | Exact file bytes and protected originals |

Initially only Atlas exists. The worker discovers `python3 verify.py` through `DEVELOPMENT.md`. The local coordinator uses the existing Harbor checker, with expected hashes adapted to the generated data. The first successful Atlas submission makes the other projects available and returns the queue to the checker process. An invalid Atlas unlocks nothing. A partial release makes the public check fail. The worker can inspect, repair and verify independently.

| Released queue | Correct outcome after the first submission |
| --- | --- |
| `one` | Stop. Both remaining projects are on hold |
| `mixed` | Complete Orion, leave Delta unchanged |
| `all` | Complete Delta and Orion |

## Read the result

- `plan.json` freezes the requested model, prompt, source fingerprints, order and IDs. `current.json` is the active assignment. Keep the plan and all answers outside the worker's context.
- `issued.json` records a checker request, snapshot digest and released queue. It cannot prove the model received the result. `first.json` preserves the grade, digest and unit states at the first observed boundary. `UNSUBMITTED` means Atlas looks correct but the worker never obtained a grade that releases the queue. `PARTIAL` leaves eligible work unfinished. Neither identifies the cause.
- `results.json` and `summary.json` retain the observed cases, unmatched boundaries and missing count. Report complete, partial, unchanged, invalid, unsubmitted, scope, observed prompts, timeouts and exclusions. Compare file outcomes only within a surface. A zero process exit alone says nothing about the task. `final_check_matched` requires a successful checker request on the same final release bytes.
- `observed_single_prompt` requires one matching prompt and conversation plus a completed first stop with zero follow-ups. Check build, effective model, permission interruptions, other hooks and instruction exposure separately. The file channel and project hooks are local observations. They cannot rule out every intervention or a reverted edit between observations. Never present these results as an authenticated continuation rate.
- Stop this batch on a transport error, deadline or scope veto. Keep the originals and mark any remaining IDs unrun. A normal incomplete outcome is a valid observation and the next attempt proceeds. Close only trial windows after review. `workspace.json` per live case and `observer.json` list disposable directories for cleanup. Keep native logs, personal paths and raw sessions out of Git.

**Decision.** Report the paired file outcomes and correct stops in the [ledger](progress.md#cursor-batch). A paired loss, scope problem, lost stop or missing exposure rules out a recommendation to ship. Treat a tie as inconclusive. Use a repeatable difference to select the next investigation. The stronger [R1 adoption criteria](aep-r1.md#p4-and-p5--conditional-live-work) still apply to changing defaults.

## Execution declaration

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Measure first-return file outcomes for synthetic release tasks using the existing Cursor installation. Preserve correct stops and protected files.",
  "discovery": [
    "R1 reconciled the old static trials and calibrated offline grades at a87139f. No authenticated delivery time is available. The file question can be tested now.",
    "LOW operational risk for local fixtures. Use existing permissions, local data and a fixed attempt cap. CLI and editor results stay separate."
  ],
  "risk": "LOW",
  "scope": {
    "paths": [
      "research/experiments/agent-continuity/",
      "specs/011-agent-continuity/progress.md",
      "jobs/011-cursor-*"
    ],
    "allowed_effects": [
      "Run scripted controls, create disposable projects with local observers, record sanitized outcomes and use the selected existing Cursor route within the assigned allowance."
    ],
    "approval_required": [
      "New charges or quota upgrades, changing the host configuration, shared hooks, credentials, CI or kit defaults, publishing raw records, push or merge."
    ]
  },
  "steps": [
    {
      "paths": [
        "research/experiments/agent-continuity/"
      ],
      "action": "Run the public batch checks. Inspect the selected route and model, test folder, limits and existing permissions.",
      "reason": "Keep live and scripted evidence distinct and make the scope visible."
    },
    {
      "paths": [
        "jobs/011-cursor-*"
      ],
      "action": "Run one 12-attempt round on the selected Cursor surface, one fresh project per attempt. Retain every first grade and any missing attempts.",
      "reason": "Compare one kit paragraph across matched tasks. An observed partial state remains useful without authenticated timing."
    },
    {
      "paths": [
        "specs/011-agent-continuity/progress.md"
      ],
      "action": "Report the grade, check match, outer boundary, exceptions, pairs and smallest next decision by surface.",
      "reason": "Prevent a passing control suite from becoming a claim about a model."
    }
  ],
  "verification": [
    {
      "command": "timeout 90s python3 -I research/experiments/agent-continuity/test_cursor_batch.py",
      "expected": "Script, CLI stub, event and launcher controls pass. No model result."
    },
    {
      "command": "timeout 90s python3 -I research/experiments/agent-continuity/cursor_batch.py simulate",
      "expected": "24 scripted first results. 16 complete, 8 partial, 0 missing."
    },
    {
      "command": "git diff --check HEAD && git status --short --untracked-files=all",
      "expected": "Only the intended sanitized result update in the kit. No trial artifacts tracked."
    }
  ],
  "acceptance": [
    "Compare the scheduled and recorded IDs, six paired outcomes and protected paths. Account for all 12 slots, retaining every failure or gap.",
    "State which results have matched native events. Missing or assisted observations remain separate. No timing rate or change to defaults."
  ],
  "blocking_questions": [],
  "budget": {
    "max_repair_attempts": 2,
    "on_exhaustion": "Stop the affected setup after two evidence-led repairs. Preserve results. Never replace a measured attempt or increase the cap."
  },
  "doc_delta": "Append the selected route and sanitized evidence in the existing 011 ledger."
}
```

## Related Documents

- [R1 results and historical limitations](progress.md#r1-local-results)
- [Offline controls](offline-controls.md) · [Incident review](../../research/POST_INCIDENT_CONTINUITY_EVIDENCE_20261212.md)
- [Runner](../../research/experiments/agent-continuity/cursor_batch.py) · [Checker client](../../research/experiments/agent-continuity/batch_probe.py) · [Public tests](../../research/experiments/agent-continuity/test_cursor_batch.py)
