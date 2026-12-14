# AEP-011-R4 · Confirm Composer clean-restraint on reserved selector tasks

**Autonomous Execution Plan (AEP) · 2026-12-14 · Maintainer research**

AEP Status: READY

**Primary question.** Does paragraph 2 of [Finish the assignment](../../AGENTS.md#finish-the-assignment) still reduce needless edits on **clean** selector starts for Composer 2.5 when the tasks are reserved and fresh (not a replay of R3 slots)?

**Starting point.** [R3 closed on main via PR #89](https://github.com/rhemzal/AI_governance/pull/89): Composer showed two clean kit-only restraint wins; Grok clean pairs tied (both arms no-edit); `live_rate_eligible=false`; Finish §2 unchanged. Confirmation requires new tasks, not re-spending R3 IDs.

**Out of scope unless separately authorized.** Shipping Finish §2; Grok rate eligibility / stem-alias rule; billing export plumbing; lower-cost series; agentsmd live; routers or model-specific kit rules.

| Assignment | Maximum model attempts | What the result can answer |
| --- | ---: | --- |
| P0 · Method freeze | 0 | Paste-only + pre-pin method from [cursor-batch.md](cursor-batch.md#cursor-editor) is the only IDE path |
| P1 · Reserved clean schedule | 0 | New offline selector schedule (clean-only pairs, new digests/seeds) passes dry run |
| P2 · Composer confirmation | 12 | Do clean kit-vs-base restraint wins replicate on reserved tasks? |
| P3 · Ledger and decision | 0 | Ship / no-ship / inconclusive for Finish §2 on this evidence alone |

## Local coordinator handoff

```text
Execute specs/011-agent-continuity/aep-r4.md P0–P3 from this revision in an
isolated worktree. Do not reuse R3 measured IDs or jobs. Keep kit defaults.
Use paste-only IDE isolation. Cap Composer at 12. No Grok spend in this AEP.
No overages, coaching, push or merge unless the operator authorizes them.
Return diff, checks, pair scorecard and the P3 recommendation even after a stop.
```

## P0 · Method freeze

Record revision and active jobs. Re-read the IDE isolation paragraph in [cursor-batch.md](cursor-batch.md#cursor-editor). Offline:

```bash
EXP=research/experiments/agent-continuity
timeout 90s python3 -I "$EXP/test_cursor_batch.py"
timeout 180s python3 -I "$EXP/cursor_batch.py" simulate --task selector --rounds 1 \
  --out jobs/011-r4-dry-01
```

Stop if paste-only / pre-pin cannot be satisfied on the host (locked seat, Fast stuck on).

## P1 · Reserved clean schedule

Add a **clean-only** confirmation schedule (six pairs → 12 arms) with digests/seeds distinct from R3 `SELECTOR_PAIRS`. Keep the same worker goal text and grader. Dry-run must show unique IDs, AB/BA clean orders, and `agent_runs=0`. Do not implement a new framework.

## P2 · Composer confirmation

Pin **Composer 2.5** (non-Fast). Run one IDE series, cap 12, paste-only. Prefer exact `composer-2.5` in stop hooks. Record `osp`, edited, state, pair scorecard. Stop the series on `second_prompt`, transport failure, or Fast contamination.

**Decision threshold (this AEP only).** At least two clean pairs with kit restrained (no edit + COMPLETE) and base needlessly edited (or PARTIAL) → confirmation signal for a **future** reserved adoption AEP, still not a ship. Zero wins or ties → keep Finish §2 unchanged without a further Composer clean probe unless tasks change again.

## P3 · Ledger and decision

Append a dated R4 section to [progress.md](progress.md). Key rows by series and slot. Cost-per-repair stays unknown without billing export. Recommendation must be explicit: no ship / confirmation signal only / inconclusive. No change to distributed `AGENTS.md` in this AEP.

## Execution declaration

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Confirm whether Composer clean-restraint from 011-R3 replicates on reserved fresh selector tasks under paste-only IDE isolation.",
  "discovery": [
    "R3 Composer clean: two kit restraint wins; Grok clean tied; live_rate_eligible false; Finish §2 not shipped.",
    "LOW risk: existing runner, subscription only, cap 12 Composer, no Grok in this plan."
  ],
  "risk": "LOW",
  "scope": {
    "paths": [
      "research/experiments/agent-continuity/",
      "specs/011-agent-continuity/progress.md",
      "specs/011-agent-continuity/cursor-batch.md",
      "specs/011-agent-continuity/aep-r4.md",
      "jobs/011-r4-*"
    ],
    "prohibited": [
      "push",
      "merge",
      "paid overage",
      "Grok spend",
      "Finish §2 text change",
      "reuse of R3 measured jobs/IDs"
    ]
  },
  "verification": [
    "test_cursor_batch.py",
    "selector dry with reserved clean schedule",
    "Composer series summary + pair scorecard in progress.md"
  ],
  "repair_budget": 2,
  "stop_conditions": [
    "second_prompt or Agents Window contamination",
    "Fast model pin",
    "cap exhausted",
    "host unlock required"
  ]
}
```
