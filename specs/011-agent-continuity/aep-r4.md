# AEP-011-R4 · Composer clean selector study (closed)

**Autonomous Execution Plan (AEP) · 2026-12-14 · Maintainer research**

AEP Status: BLOCKED

**This status applies to replay only.** All 12 attempts were used. The [original declaration and handoff](https://github.com/rhemzal/AI_governance/blob/12c6f0b2a6e376847888138d828d76a3f4e36ec2/specs/011-agent-continuity/aep-r4.md) failed the repository's declaration check. The new block below records the present restriction. It cannot certify the earlier run.

The [ledger](progress.md#011-r4--composer-clean-confirmation) retains the results. The schedule changed sample labels while reusing the clean R3 selector input. Treat “reserved” below as the original intent. The study did not establish generalization or a worker check. Start the [R5 and 012 handoff](aep-r5.md#local-coordinator-handoff) for offline work.

## Original protocol for reference only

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

The original handoff expired when slot 0012 was used. The following P0–P3 instructions are historical.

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

## Replay declaration

```aep
{
  "schema_version": 1,
  "status": "BLOCKED",
  "objective": "Prevent reuse of the closed R4 series as a fresh confirmation.",
  "discovery": [
    "All 12 Composer slots are accounted for. The clean selector input repeats across pairs and overlaps R3.",
    "LOW risk for read-only inspection. The original declaration at 12c6f0b failed schema validation."
  ],
  "risk": "LOW",
  "scope": {
    "paths": [
      "specs/011-agent-continuity/aep-r4.md",
      "specs/011-agent-continuity/progress.md"
    ],
    "allowed_effects": [
      "Inspect the original protocol and ledger without modifying the observations."
    ],
    "approval_required": [
      "Any further trial requires a separate plan, distinct tasks and an explicit budget."
    ]
  },
  "steps": [
    {
      "paths": [
        "specs/011-agent-continuity/progress.md"
      ],
      "action": "Check the twelve historical slots and the restriction on reuse.",
      "reason": "No reserved confirmation set or remaining attempts exist in R4."
    }
  ],
  "verification": [
    {
      "command": "env -u PR_BODY timeout 15s python3 ci/validate_aep.py --changed-files 5 < specs/011-agent-continuity/aep-r4.md",
      "expected": "PASS for this BLOCKED replay declaration only."
    }
  ],
  "acceptance": [
    "No R4 slot may be reopened. Keep the original table and decision traceable."
  ],
  "blocking_questions": [
    "Which independently reserved tasks and separately authorized attempt budget would support a new study? R4 has neither."
  ],
  "budget": {
    "max_repair_attempts": 0,
    "on_exhaustion": "Do not retry R4. Continue the independent offline handoff in R5."
  },
  "doc_delta": "Close reuse of the R4 protocol. Preserve its original execution record."
}
```

## Related Documents

- [R4 observations and interpretation](progress.md#011-r4--composer-clean-confirmation)
- [Measurement repair](aep-r5.md)
- [Declaration format](../../usage/AEP_VALIDATION.md)
