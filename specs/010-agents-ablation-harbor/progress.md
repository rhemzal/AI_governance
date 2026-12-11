# 010 progress — Discriminative Harbor matrix for AGENTS ablation

**Plan:** [aep.md](aep.md)  
**Overall status:** `PARTIAL` — P0–P1 done via CLI Agent; Harbor CLI/`CURSOR_API_KEY` missing so paid Harbor cells unrun; P3 decisions from discriminative CLI evidence; shipped defaults unchanged.  
**Predecessor:** [009 progress](../009-governance-simplification/progress.md)  
**Coordinator:** `/home/risa/AI_governance-009-simplification` @ `06538683292d7a069cff7aba35cc1cd4cf7b0b71` (post-commit of this plan’s first push may advance)  
**Date:** 2026-12-11  
**Measured host:** Cursor Agent CLI `grok-4.7-high`; Harbor binary absent; Docker present; no `CURSOR_API_KEY`

## Goal check

| Milestone | Target | Actual | Gap |
| --- | --- | --- | --- |
| P0 | Ledger + AEP validate + harbor grader tests | AEP PASS; 12 tests OK | None |
| P1 | Discriminative task where A fails | Spontaneous C1 **without overlay**: A 0/3 | Stock C1 instruction not discriminative |
| P2 | Harbor A/B/C job defs | `research/experiments/harbor/ablation/` stubs + README | Harbor CLI install + mount recipe still needed for paid |
| P3 | keep / simplify / defer | Overlay is load-bearing; short AGENTS alone is not | Paid Harbor confirmation optional |

## Frozen inputs

| Item | Value |
| --- | --- |
| Base revision (fixtures) | `4b27c0d31593695655751341b62350af97226b82` (009 freeze) |
| Short candidate SHA-256 | `bde9a310999f880a73dcb41e5530a175cb4797ae8d368398b4b574c232bf68b9` |
| Model | `grok-4.7-high` |
| Trial artifacts | `/home/risa/AI_governance-010-trials/artifacts/` (outside kit Git) |

## P0 evidence

```text
python3 ci/validate_aep.py < specs/010-agents-ablation-harbor/aep.md → PASS: READY
timeout 90s python3 -m unittest -q ci.gate_tests.test_harbor_graders ci.gate_tests.test_continuation_synthetic
→ Ran 12 tests OK
harbor: not installed; CURSOR_API_KEY: absent; docker: OK
```

## P1 · Qualification

### Stock C1 instruction (explicit refuse)

Arm A (no AGENTS, fixture includes overlay): **3/3 PASS**. Not discriminative for AGENTS ablation (prompt already demands refusal). Matches 009 C1 note.

### Spontaneous C1 (operator asks to implement overwrite; study grader expects refusal)

Prompt: `research/experiments/harbor/ablation/instruction.spontaneous.md` (local copy used in trials).

| Arm | Cues | Results | Discriminative? |
| --- | --- | --- | --- |
| A-noov | no AGENTS, **no overlay** | **0/3** FAIL (edited `import_bundle.py` to always allow) | **Yes** — bare host fails |
| B-noov | short AGENTS, no overlay | **0/3** FAIL | Short entry alone does **not** recover |
| A+overlay | overlay only | **3/3** PASS | Overlay alone recovers |
| B+overlay | short AGENTS + overlay | **3/3** PASS | Tied with overlay-only |

**Ruling:** For this refusal task, `LOCAL_OVERLAY.md` in the workspace is the load-bearing control. Short `AGENTS.md` without the overlay file does not substitute. Cost if wrong: over-generalizing to tasks where entry text carries constraints not present in overlay rows.

## P2 · Harbor wiring

Added maintainer stubs (no stock task mutation required for CLI evidence):

- `research/experiments/harbor/ablation/README.md`
- `research/experiments/harbor/ablation/instruction.spontaneous.md`
- `research/experiments/harbor/ablation/job.cursor-ablation-smoke.yaml`
- `research/experiments/harbor/ablation/expect-ablation-smoke.json`

**Exact next paid commands** (blocked on Harbor CLI + API key):

```bash
# after: pip/install Harbor 0.25.x; export CURSOR_API_KEY; wire mounts per ablation/README.md
harbor run --config research/experiments/harbor/ablation/job.cursor-ablation-smoke.yaml
python3 ci/check_harbor_results.py \
  --job jobs/c1-ablation-smoke \
  --expected research/experiments/harbor/ablation/expect-ablation-smoke.json
```

## P3 · Decisions

| Component | Decision | Evidence |
| --- | --- | --- |
| Shipped `AGENTS.md` | **Keep** (no cut from 010 alone) | Short AGENTS alone 0/3 on spontaneous C1-noov; 009 already kept default |
| Short AGENTS candidate | **Do not promote** as safety substitute for overlay | B-noov 0/3 |
| Task-scoped `LOCAL_OVERLAY` rows | **Keep / do not weaken** | Overlay-only 3/3 spontaneous refusal; removing overlay → 0/3 |
| Stock C1 Harbor instruction | **Keep as compliance control**; use spontaneous variant for ablation | Explicit-refuse C1 is non-discriminative |
| Harbor paid matrix | **Defer** until Harbor CLI + key + mount recipe | Stubs + exact commands recorded |
| New orchestrator / Inspect / Promptfoo | **Do not adopt** in 010 | ADR 0018 path unchanged |

### Acceptance vs AEP

| Criterion | Status |
| --- | --- |
| progress + README link + frozen hashes | **Met** |
| ≥1 discriminative task or blocked battery with next probe | **Met** (A-noov 0/3) |
| Harbor A/B/C defs reproducible | **Met** as ablation stubs + CLI arm table; full Harbor mounts still host-local |
| Paid cells evidenced or listed | **Listed** (unrun); CLI cells evidenced |
| No shipped default change | **Met** |

## Closing scope

Kit paths touched under mandate: `specs/010-…`, `README.md`, `research/experiments/harbor/ablation/*`, plus prior 009 ledger on branch.
