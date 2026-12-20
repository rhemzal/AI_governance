# Quick Guide / Cookbook (Use This Kit Immediately)

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it into another repository, keep this line to preserve traceability._

## Practical Recommendations

This is the fastest path to get value from this repository.

## 0) What You’re Trying to Achieve

- Prevent architecture drift during AI-assisted changes.
- Keep tests and documentation aligned with behavior.
- Make decisions explicit (ADRs) so the AI stops guessing.

## 1) 10-Minute Adoption (Any Repo)

Pick the four scales before installing more. Default for a serious solo AI-assisted project:

**`standard` + G2 + CM0 + adoption tier A.**

| Scale                    | Choose                                            | Default                                  | Where                                    |
| ------------------------ | ------------------------------------------------- | ---------------------------------------- | ---------------------------------------- |
| Bundle                   | How much kit to import                            | `standard` (`minimal` for a short trial) | `usage/ADOPTION_BUNDLES.md`              |
| Governance Level (G0–G4) | How much process the project needs                | **G2**                                   | `constitution/ADAPTIVE_GOVERNANCE.md`    |
| CI Maturity (CM0–CM3)    | Which CI/review gates to wire now                 | **CM0** first                            | `usage/ADOPTION_ENFORCEMENT_CONTRACT.md` |
| Adoption tier (A/B/C)    | Snapshot vs procedures vs experimental host stack | **A**                                    | `usage/ADOPTION_SCOPE_AND_HOSTS.md`      |

Then:

1. Import the chosen baseline from `kit-manifest.yml` (add `architecture` / `research` only when needed).
2. Link imported paths from your repo’s main README (so developers find them).
3. Merge a short host entry into each IDE/agent instruction file you actually use (see Other agents below).
4. Day-to-day: daily enforcement prompt. High-risk: full enforcement + compliance report; an ADR only when Architecture Selection and Gate A3 require one.

Keep both notices in the kit directory alongside the provenance banners.
`LICENSE` covers documentation and other non-code material (CC BY 4.0).
`LICENSE-CODE` covers code (MIT). The project keeps its own license at its root.

### Other agents

Cursor and VS Code + GitHub Copilot have documented routes. For any other AI agent or harness: keep host `AGENTS.md` as policy, merge a short pointer into that harness's native instruction file, and stay on **tier A** until a fresh session proves discovery. Do not install tier B/C by guessing skill or Stop paths. Detail: `usage/ADOPTION_SCOPE_AND_HOSTS.md` § Other agents.

## 2) Copy-Paste Prompts (Recipes)

### Recipe A — Daily (90% of work)

Paste this at the top of your prompt:

- `constitution/AI_ENFORCEMENT_DAILY.md`

Then ask:

- “List the files you will change and why. Keep the diff minimal.”
- “Add tests in the correct layer. If unclear, propose options.”

### Recipe B — High-Risk Change (Boundaries / Contracts)

Paste this at the top of your prompt:

- `constitution/AI_ENFORCEMENT.md`

Then require:

- a compliance report
- an ADR only when `constitution/AI_RULES.md` (Architecture Selection) and Gate A3 in `ci/ARCHITECTURE_GATES.md` require one

### Recipe C — Behavior Change With Docs

Add:

- “Include the `### DOC DELTA` block in your output (see `usage/HOW_TO_USE_WITH_COPILOT.md`).”

### Recipe D — Adoption Assessment (Existing Repo; Kit Imported)

Use this when the kit is already present in the repo and you want an AI to recommend what to adopt (and in what order) without blindly copying everything.

**Scope:** Use `usage/PROACTIVE_TRIGGER_MAP.md` to narrow discovery — if only `minimal` is imported, do not audit the full kit tree; assess what is present and what to add next per `usage/ADOPTION_BUNDLES.md`.

Paste this prompt:

```
Load `constitution/AI_RULES.md` and `usage/PROACTIVE_TRIGGER_MAP.md`.
This task is assessment-only: do not change code/docs; do not propose diffs unless I ask.

Context:
- This is an existing repository adopting the AI_governance kit.
- The kit is already available in this repo (folders like `constitution/`, `usage/`, `adr/`).
- Identify which bundles appear imported (minimal only vs standard vs more) before scoping assessment.

Assess the current repo state and recommend an adoption order:
1) **Findability**: where are the governance docs, ADRs, CI definitions, and notes (`notes/`)?
2) **Architecture boundaries**: what appears to be core vs integration boundary today? Where is boundary drift risk highest?
3) **Tests**: what is the current test posture? Are tests deterministic/headless? Where are the biggest gaps?
4) **Docs drift**: which docs likely drift from behavior? Are there duplicated sources of truth?
5) **CI readiness**: which gates can be automated immediately (high-signal) vs which require prerequisites?

Output:
- A short assessment (bullets).
- ADOPTION BUNDLE TRIAGE (if expansion needed): 1 baseline + max 1 optional per usage/ADOPTION_BUNDLES.md.
- Four choices with prerequisites: bundle, Governance Level (G), CI Maturity (CM0 → CM3), adoption tier (A/B/C). Default unless justified: standard + G2 + CM0 + tier A.
- What to defer (and why). This assessment ends at **tier A** unless the operator already authorized tier B or C; do not install the experimental stack from assessment alone.
- List any missing information you could not infer (max 3 questions).
```

### Recipe E — Adoption Assessment (Existing Repo; Kit Not Yet Imported / URL Reference)

Use this when the kit is not yet imported and you only have a Git URL reference. The goal is to decide how to import first, then run Recipe D.

Paste this prompt:

```
This task is assessment-only: do not change code/docs.

Context:
- This is an existing repository considering adoption of the AI_governance kit at: <PASTE_GIT_URL_HERE>
- Assume the kit is not yet imported unless you see it in the repo.

1) Recommend an import approach (Copy vs Submodule vs Fork) based on practical constraints (team workflow, desired update cadence, willingness to customize).
2) Read `kit-manifest.yml` and `usage/ADOPTION_BUNDLES.md` — run bundle triage: 1 baseline (`minimal` or `standard`) + max 1 optional (`architecture` or `research`). Do NOT recommend `full` for a trial without explicit governance-baseline justification.
3) Output ADOPTION BUNDLE TRIAGE block (see usage/ADOPTION_BUNDLES.md).
4) Recommend Governance Level (G), CI Maturity (CM), and adoption tier (A/B/C). Default unless justified: G2 + CM0 + tier A.
5) After import, instruct me to run Recipe D for the staged plan inside the chosen tier. Do not install tier B procedures or tier C experimental stack from this assessment.

Output:
- Recommended import approach + why.
- ADOPTION BUNDLE TRIAGE (baseline, optional, deferred, full justified yes/no).
- G, CM, and tier recommendation (assessment ends at tier A unless I already authorized more).
- Next steps checklist (human-doable).
```

### Recipe F — Architecture Decision Precheck (Before Style / ADR)

Use before picking hexagonal vs layered vs event-driven vs hybrid, or before architecture-impacting implementation.

1. Paste the prompt from `architecture/ARCHITECTURE_DECISION_PROMPT.md` (step A precheck, then step B RAG triage).
2. Require `ARCHITECTURE DECISION PRECHECK` and `ARCHITECTURE RAG TRIAGE` output blocks.
3. If `ADR required: yes`, stop and use `adr/ADR_TEMPLATE.md` before code changes — do not load `architecture/rag/` beyond the triaged notes.

### Recipe G — Governance Audit (Kit or Imported Repo)

Use quarterly, before a release tag, or after `[Import bundle change]` / governance-impacting edits.

For **release** or **quarterly** scope on this kit repo, run **Full audit waves** (0–8) in `usage/AUDIT_PLAYBOOK.md`; track status in the upstream-only ledgers `usage/AUDIT_REPORT.md` and `usage/FIX_PLAN.md` (excluded from import bundles — see [MAINTAINER_LEDGERS.md](./MAINTAINER_LEDGERS.md)). Adopters record their own audit/fix notes outside the vendor snapshot.

Paste this prompt (or use AI-Assisted Audit Prompt in `usage/AUDIT_PLAYBOOK.md`):

```
Role: Strict governance reviewer.
Load `usage/AUDIT_PLAYBOOK.md`.

Step 0 — Scope triage (mandatory before Steps 1–5):
- Pick scope: post_import | prefix | release | quarterly
- If post_import: after kit import. If prefix: single path change. If release/quarterly: full audit.
- Load only the mandatory input subset for that scope (see Audit scope triage table).

Goal: Find contradictions, duplication, unenforceable rules, missing theory support (within scope).

Constraints:
- Propose minimal diffs; prefer consolidating into existing docs.
- Use the Findings Format from the playbook (ID, Severity, Category, Evidence, Impact, Fix proposal, Verification).
- Record scope coverage, evidence, and limitations; findings and their severity have no quota. Zero findings is valid when substantiated.
- Drift scenarios: 1 for scoped; 3 for release/quarterly.

Deliverables:
- On the kit upstream checkout: update `usage/AUDIT_REPORT.md` and `usage/FIX_PLAN.md`
  (wave status / backlog). Those files are excluded from import bundles
  ([MAINTAINER_LEDGERS.md](./MAINTAINER_LEDGERS.md)).
- On an adopter repo: write the same deliverables under a host-owned path.
```

For audit Recipe G on this kit, use a full kit checkout (not only a vendor snapshot) so maintainer ledgers and the Doc Hygiene Checklist are available; complete the checklist as part of Step 1 evidence.

### Recipe H — Debugging (Triage First)

Use when troubleshooting, performance investigation, or test diagnosis — before the assistant jumps to a fix.

**Default (unclear cause or first fix failed):** paste **Prompt 7** from `usage/DECISION_PROMPTS_DEBUGGING.md`, then **Prompt 6** if the scientific path applies.

**Known domain:** use domain prompts **2–5** (playback, MCP, flakes, minimal repro) from the same file.

**Explicit strategy comparison** (operator wants pros/cons among options): use **Prompt 1** only when cause is already proven, or after Prompt 7 narrowed candidates.

```
Load usage/DEBUGGING_EFFECTIVENESS_CATALOG.md (Scientific method triage section only)
and usage/DEBUGGING_ACCELERATION_PLAYBOOK.md.

Before changing code:
1. Risk preflight: LOW or HIGH.
2. Run Prompt 7 (method triage) — max 3 pattern IDs; do not dump the full catalog.
3. If scientific path: Prompt 6 (falsification) before any product fix.
4. Recommend one path with smallest useful verification scope.
5. Include assumptions, risks, verification steps, and PR evidence output.

Issue:
<PASTE SYMPTOM OR FAILURE>
```

When cause is unclear or the first fix failed, use **Prompt 7** (triage) then **Prompt 6** (hypothesis falsification) — not another blind implementation guess or catalog-wide pattern listing.

### Recipe I — AI Productivity Calibration (Phase 0 plan + post-task ledger)

Use at project start or when building a local productivity dataset. Requires `usage/AI_PRODUCTIVITY_CALIBRATION.md` (standard bundle).

**Before the task** — paste:

```
Load usage/AI_PRODUCTIVITY_CALIBRATION.md.

Planning mode: COLD_START (Phase 0).
Do NOT state calendar time estimates for human teams or AI assistants.

Plan this task with:
- task_class (from taxonomy)
- explicit file paths and steps
- AI iteration budget (count, not minutes)
- verify command (repo-local)
- Risk: LOW | HIGH

If AEP is required, include Planning mode: COLD_START and omit ETA fields.

Task:
<PASTE TASK>
```

**After the task closes** — paste:

```
Load usage/templates/AI_PRODUCTIVITY_LEDGER.template.md.

The task is closed. Produce a ledger entry for notes/local/ai-productivity/ledger.md with:
- required fields: task_id, date, task_class, risk, T_ai_active, T_lead, ai_iterations
- recommended fields where known: T_scope, T_operator, T_verify, T_review, T_docs, T_fixups, human_rescue, verify_failures, scope_expansion

Do not invent T_human_manual. Use human_source: unknown unless I provide measured data.

Task summary:
<PASTE WHAT WAS DONE>
```

### Recipe J — Upgrade Engineering Methods in an Existing Project

```text
Use the existing task mandate; assess first and implement the authorized pilot/update.
1. Inspect active agent instructions, imported kit SHA/selection, local overrides,
   current verification commands and recurring failures. Preserve host-owned files.
2. Read AI_RULES §6.5 and the baseline ENGINEERING_METHODS_ADOPTION guide.
3. Choose one real slice and one smallest useful improvement, or explain why the
   current method is sufficient. State baseline/gap, acceptance observation and limits.
4. For an authorized upgrade, prepare a pinned candidate and reconcile host routes.
   For an authorized pilot, use existing commands and prove useful before/after behavior.
5. Promote only stable scoped outcomes to the existing verifier. Consider a legacy
   finding-set ratchet only if the existing scanner lacks equivalent baseline support.
6. Report adopted/deferred items, verification, owner/revisit trigger and rollback.
Do not add a new workflow framework, rewrite the whole project, or claim adoption from
copied files alone. Do not activate downstream controls outside the task's authority.
```

Use kit-relative `usage/AI_ENGINEERING_METHODS.md` and
`usage/ENGINEERING_METHODS_ADOPTION.md`; both are included in minimal.

## 3) When an ADR is required

Follow `constitution/AI_RULES.md` (Architecture Selection) and Gate A3 in `ci/ARCHITECTURE_GATES.md`:

- The first selection of an architecture style is recorded as an ADR.
- A later reversible change inside that style does not require a new ADR.
- A change of boundaries, layering, or cross-cutting patterns follows Gate A3. An ADR is recommended at Governance Level G3 and mandatory at G4. Adopter CI requires it at CI Maturity CM3.

Start the record from `adr/ADR_TEMPLATE.md`.

## 4) Minimal PR Rules (Even Without CI)

- Keep PRs small (one intent).
- Require `### DOC DELTA` for behavior changes.
- Require an ADR when section 3 requires one.
- Treat failing tests as a hard stop.

## 5) CI On-Ramp (Add Later)

When ready, implement these gates in your CI tool:

- `ci/ARCHITECTURE_GATES.md`
- `ci/TEST_GATES.md`
- `ci/DOC_GATES.md`
- `ci/INTERFACE_GATES.md` (if you have interfaces)

## 6) “Where Do I Start Reading?”

1. `constitution/AI_RULES.md`
2. `constitution/AI_ENFORCEMENT_DAILY.md`
3. `usage/HOW_TO_USE_WITH_COPILOT.md`
4. `usage/HOW_TO_USE_WITH_VSCODE.md`
5. `adr/ADR_TEMPLATE.md`

## Related Documents

- `usage/AI_PRODUCTIVITY_CALIBRATION.md`
- `usage/DEBUGGING_EFFECTIVENESS_CATALOG.md`
- `usage/DEBUGGING_ACCELERATION_PLAYBOOK.md`
- `usage/DECISION_PROMPTS_DEBUGGING.md`
- `usage/AUDIT_PLAYBOOK.md`
- `architecture/ARCHITECTURE_DECISION_PROMPT.md`
- `README.md`
- `usage/HOW_TO_IMPORT.md`
- `usage/HOW_TO_USE_WITH_COPILOT.md`
- `usage/HOW_TO_USE_WITH_VSCODE.md`
- `constitution/AI_RULES.md`
- `constitution/AI_ENFORCEMENT.md` and `constitution/AI_ENFORCEMENT_DAILY.md`
- `adr/ADR_TEMPLATE.md`
