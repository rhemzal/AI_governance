# CI Minimum Adoption (Start Small, Stay Enforceable)

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it into another repository, keep this line to preserve traceability._

This kit provides CI gates as **principles** (not tool-specific implementations).
If you are adopting the kit in an existing repo, you can start with a minimal set of checks that produces immediate governance value.

**Terminology:** **CI Maturity (CM0–CM3)** here is not the same as **Governance Level (G0–G4)** in `constitution/ADAPTIVE_GOVERNANCE.md`. See `architecture/TERMINOLOGY_GLOSSARY.md`.

## Minimum Viable CI (Recommended Order)

### Step 1 — Doc Hygiene Gate (Fast)

Goal: prevent documentation drift and broken references.

- Add a documentation hygiene check to CI (fast, deterministic).
- Require CM0 hygiene evidence for relevant changes. Use an always-reported required status only when the host supports it; otherwise use PR/manual evidence. Do not mark the path-filtered starter workflow as an unconditional required status check. No paid GitHub feature is mandated.
- **This kit repo (maintainer dogfood):** CI runs `.github/workflows/doc-hygiene.yml`, `aep-advisory.yml`, `adr-required.yml`, `doc-delta-advisory.yml`, and `governance-waiver-advisory.yml` — stricter than default adopter **CM0** (see `usage/ENFORCEMENT_MATRIX.md` → Kit repo vs adopter).
- **Downstream adopters:** copy/adapt steps from `usage/CI_STARTER_WORKFLOWS.md`; the optional AEP gate also needs `ci/validate_aep.py` from the same kit revision.

Why first: it is deterministic, fast, and enforces “single source of truth” behavior.

### Step 2 — Determinism / Non-Interactive Gate (Fast)

Goal: avoid human-in-the-loop tests and flaky pipelines.

- Enforce `ci/TEST_GATES.md` Gate T1 (headless, deterministic tests).
- Add timeouts to test execution.

Why second: it directly supports AI-heavy iteration and reduces “rerun until green”.

### Step 3 — Boundary Integrity Gate (Incremental)

Goal: stop architectural erosion early.

- Enforce `ci/ARCHITECTURE_GATES.md` Gate A1 (boundary integrity).
- Start with the simplest mechanism your stack supports:
  - import allow/deny lists
  - dependency graph checks
  - static analysis rules

Why third: it’s highly valuable, but language/tooling dependent.

## Progressive Adoption (Keep Automation On, Avoid Noisy Failures)

The goal is not “CI on at any cost”. The goal is **automation-aligned enforcement** that matches the current state of the project.

If you wire automated CI jobs for gates you cannot satisfy yet (e.g., no tests exist, no boundary tooling exists), you will get constant failing checks and adoption will stall.

Use staged **CI Maturity (CM)**. Keep automation running, but keep early checks **informational / non-required** until prerequisites exist.

### CI Maturity Levels (CM0–CM3)

- **CM0: Doc hygiene (required when `standard` bundle adopted)**
  - Checks: documentation hygiene (broken references, drift, duplication signals)
  - Prerequisites: none (should be passable immediately)

- **CM1: Deterministic tests (required once tests exist)**
  - Checks: `ci/TEST_GATES.md` Gate T1 expectations
  - Prerequisites: at least one deterministic test suite exists and can run headlessly with timeouts

- **CM2: Boundary integrity (required once enforceable)**
  - Checks: `ci/ARCHITECTURE_GATES.md` Gate A1; DOC DELTA (D2) on behavior-changing PRs
  - Prerequisites: a tooling mechanism exists (static analysis / import allow/deny / dependency graph) and boundary terms are agreed

- **CM3: Stable risk signals and governance-aware ADR check**
  - Checks: coverage (T2) and flakiness (T4) remain advisory signals; A3 warns at G3 and is required/blocking at G4 on governance-impacting paths
  - Prerequisites: stable test execution history; declared Governance Level; agreed ownership for waivers and quarantine policies

Declare your active CM level in `governance/LOCAL_OVERLAY.md`. Defaults per bundle: `usage/ADOPTION_ENFORCEMENT_CONTRACT.md`.

## CI Execution Hygiene (Recommended)

Beyond what CI checks, how CI runs also matters for adoption and feedback quality.

### Concurrency Groups (Cancel Stale Runs)

Configure CI to cancel in-progress runs on feature branches when a new push arrives, but never cancel runs on the main/default branch.

Example pattern (GitHub Actions):

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: ${{ github.ref != format('refs/heads/{0}', github.event.repository.default_branch) }}
```

Why: avoids wasting resources on outdated commits; keeps feedback loops fast during active development.

### Job Timeouts

Add explicit wall-clock timeouts to CI jobs. This prevents hung jobs from blocking the pipeline indefinitely.

This complements `constitution/AI_RULES.md` §6.2 (non-interactive execution & time limits), which applies to commands; CI jobs themselves also need time bounds.

### Dependency Caching

Cache dependencies (pip, npm, Maven, etc.) across CI runs to reduce feedback time. Faster CI = faster adoption = less temptation to skip checks.

## What to Do If You Have No CI Yet

- Apply the same gates as PR checklist items (human review) until CI exists.
- Do not weaken the rules; only change the enforcement mechanism.
  - Note: this is a temporary enforcement mode (human-review fallback). Governance stays normative; the target state is CI-backed enforcement.

## Related Documents

- `usage/ENFORCEMENT_MATRIX.md`
- `usage/ADOPTION_ENFORCEMENT_CONTRACT.md`
- `architecture/TERMINOLOGY_GLOSSARY.md`
- `ci/DOC_GATES.md`
- `ci/TEST_GATES.md`
- `ci/ARCHITECTURE_GATES.md`
- `constitution/AI_ENFORCEMENT.md`
