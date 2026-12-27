# Development Guide

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it into another repository, keep this line to preserve traceability._

## Documentation Hygiene (Kit Repo)

This kit repo ships **reference CM0–CM1 workflows** under `.github/workflows/` (inline shell/Python + `yq` + `lychee`, plus scoped Python standard-library AEP and import tools). Maintainers run stricter dogfood than default adopter CM0 — see `usage/ENFORCEMENT_MATRIX.md`. Adopters copy/adapt YAML blocks from `usage/CI_STARTER_WORKFLOWS.md` into their CI platform.

Before PRs that touch documentation or import bundles, complete the **Doc Hygiene Checklist** below (or rely on CI when it covers the same checks). Paste results into the PR or `usage/AI_RUN_EVIDENCE.md` when running manually.

See `ci/DOC_GATES.md` for gate principles, `usage/ENFORCEMENT_MATRIX.md` for what is automated vs manual, and `usage/PROACTIVE_TRIGGER_MAP.md` for path-prefix triggers.

### CI vs manual checklist (kit repo)

| Checklist item                               | Kit CI (`doc-hygiene`)                                                               | Manual / other CI                              |
| -------------------------------------------- | ------------------------------------------------------------------------------------ | ---------------------------------------------- |
| 1. Manifest paths and selected import safety | Yes (upstream catalog + bundle regression fixtures)                                  | Adopters compare only their declared selection |
| 1b. Bundle public neutrality                 | Yes (all nine selections, with an explicit `full` scan)                              | —                                              |
| 2. Hub links                                 | Yes (lychee)                                                                         | —                                              |
| 3. Bundled cross-refs                        | Yes (inline shell; respects `exclude`)                                               | —                                              |
| 4. Provenance                                | Yes                                                                                  | —                                              |
| 5. Terminology                               | —                                                                                    | Review                                         |
| 6. Related Documents                         | —                                                                                    | Review                                         |
| 7. Import bundle change                      | —                                                                                    | Review + `CHANGELOG.md`                        |
| D5 anti-fragmentation                        | Error (PR, new repo-owned Markdown: index links + D5 overlap/consolidation evidence) | —                                              |

**Other kit workflows:** `aep-advisory.yml`, `adr-required.yml`, `doc-delta-advisory.yml`, `governance-waiver-advisory.yml`.

### GitHub Actions budget (kit repo)

Maintainer CI is stricter than adopter **CM0**, but workflows are tuned to avoid redundant minutes:

| Pattern                                     | Where                                | Why                                                                                                                             |
| ------------------------------------------- | ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------- |
| `paths-ignore` on doc-only prefixes         | `aep-advisory`, `doc-delta-advisory` | Pure Markdown and documented documentation paths skip advisories; workflow and governance implementation files remain in scope. |
| PR-body revalidation                        | `doc-delta-advisory`                 | The `edited` event reruns DOC DELTA checks after a description-only edit on matching PRs.                                       |
| PR-only `doc-hygiene` + `workflow_dispatch` | `doc-hygiene`                        | No duplicate full hygiene run on every `main` push after merge.                                                                 |
| Conditional AEP unittest                    | `aep-advisory`                       | `ci/tests` runs only when `ci/validate_aep.py` or `ci/tests/**` changed.                                                        |
| Narrow `spec-gates-kit-advisory` paths      | `spec-gates-kit-advisory`            | `ci/gate_tests` regressions stay on `doc-hygiene` only.                                                                         |

Adopters copying starters from `usage/CI_STARTER_WORKFLOWS.md` may add the same `paths-ignore` block if Actions minutes matter; the starter blocks stay minimal by default.

### Local verification (tool-agnostic)

Run the reference-validator regression tests before changing its code, workflow, or schema:

```bash
timeout 60s python3 -m unittest discover -s ci/tests -v
```

The AEP suite uses the Python standard library only. Changes to the boundary recipes, ADR workflow or their starters also require the executable reference fixtures (Python 3.9+, Bash and Git):

```bash
timeout 120s python3 -m unittest discover -s ci/gate_tests -v
```

For full Spec Kit coverage, run discovery with the pinned interpreter.
Both maintainer jobs [prepare Spec Kit](https://github.com/rhemzal/AI_governance/blob/main/.github/scripts/prepare-spec-kit-tests.sh)
before starting the test timer. The resume test uses the path below directly.
The engine probe uses the active Python. A missing or broken installation
must fail setup in CI. Check the test summary for skips on a local run.

```bash
# In a fresh Linux checkout with Python 3.12. Reuse a matching environment if present.
python3 -m venv .tools/specify-venv
timeout 120s .tools/specify-venv/bin/python -m pip install --no-input 'specify-cli==1.5.1'
PATH="$PWD/.tools/specify-venv/bin:$PATH" bash ci/kit_maintenance_acceptance_cmd.sh
```

After a governed Spec Kit workflow run, read `specs/<feature>/acceptance-run-evidence.md`
(or `.specify/acceptance-run-evidence.latest.md` when no feature is selected). The
workflow's final shell step and direct `bash ci/run_task_acceptance_check.sh` share
that runner. An explicit `TASK_ACCEPTANCE_CMD` wins. Otherwise the runner uses
`ci/adopter_task_acceptance_cmd.sh` when the installer saved one, then
`ci/kit_maintenance_acceptance_cmd.sh` in a kit checkout. Set the explicit command
when the task's check differs from the saved project command.

For kit maintenance, `bash ci/kit_maintenance_acceptance_cmd.sh` now **runs**
all of `ci/gate_tests` with a 120-second timeout. Run it directly for diagnostics.
Only callers that need command text should pass `--print`. Use a matching pin for
the helper and runner. The suite uses Linux tools and can download pinned yq
and lychee on a cold cache. An unavailable prerequisite leaves the check open.

For a task, choose a command that fails on a partial result. For example, from
the kit root exercise both the selector tests and the public copy and unrelated
path checks. Here the second command must pass even if the first one succeeds.

```bash
TASK_ACCEPTANCE_CMD='python3 -m unittest ci.gate_tests.test_select_overlay_rows &&
  python3 -m unittest ci.gate_tests.test_continuation_synthetic' \
  timeout 60s bash ci/run_task_acceptance_check.sh
```

The runner prints the command status, `Task outcome: NOT ASSESSED` and the next
check on stderr. It discards the child command's output. Match the observed
outputs to the original criteria before declaring completion.
The runner reports the exit code of the selected command. A final successful
command after a semicolon can mask an earlier failure.

These fixtures execute the published inline blocks, compare starter/reference parity, and exercise disposable repositories including a shallow PR merge. Filesystem permission cases require an unprivileged POSIX runner (the kit CI runner); they are explicitly skipped under root, which bypasses `chmod`. A separate injected scanner-error case runs under either identity. Kit `doc-hygiene` runs this suite without adding a product boundary gate. The same suite checks `ci/claim_cards.json` (ADR-0014) and executes DOC DELTA and governance-waiver checks against empty and populated fixtures. DOC DELTA defaults to advisory (warn/pass); `DOC_DELTA_MODE=required` fails without evidence, while governance waivers remain advisory. The acceptance-runner source and its diff-identity helper are included in the `doc-hygiene` path filters. The claim-card checker does not grade whether a thesis is true. An integrated card must name a `def test_` line that unittest discovery collects and that asserts a runtime value. A literal, or a name assigned from a literal in that straight-line block, does not count. The checker does not run that test. The same suite plants failures for the doc-hygiene root-file, Provenance header, new-doc link and D5 review evidence, bundled cross-ref, and manifest path steps. Stub fixtures supply yq's path list. One canary runs the yq release named in the workflow against this repo. One runs the named lychee release offline against the hub files. Offline mode does not prove remote URLs. The suite also calls the experimental Cursor stop script with a fake verifier. That is the script contract, not a native host dispatch. It also shows that a numbered ADR whose body is only TODO still satisfies the presence check, and that hand-written test evidence can assess as VERIFIED without a runner while emitting ADVISORY stderr for missing artifact paths. A READY plan with no method field still passes schema version 1. Hand-written finding reports with no new identity pass the comparator without a scanner. A constitution file that no card names does not fail the claim-card checker. A passing doc-hygiene root-file step does not close an open finding. The recorded native stop log is empty. As of 2026-11-03, B6–B8 trial records exist under `research/benchmark_trials/`; B5 still has no record. The provable-enforcement fragment is not wired into kit gates. On kit pull requests, a `constitution/` change fails `doc-hygiene` unless `ci/claim_cards.json` is added or modified and still present. A typo needs that touch. Adopters do not run this coupling. ADR-0014 records the closure criterion and the accepted limits.

### Review the copy-import surface

Run the bundle suite below in the upstream checkout. It checks all nine
baseline and add-on combinations using the same snapshot bytes as the
importer. For a single selection run
`python3 -m ci.check_bundle_neutrality --source . --manifest-json /tmp/ai-governance-manifest.json --bundles standard,research`.
All selected files must be readable UTF-8. A finding gives the location and
category. Inspect it locally and keep matched data out of public logs.

Review new GitHub targets before adding a lowercase owner/repository pair to
`REVIEWED_REPOS` in `ci/check_bundle_neutrality.py`. Confirm that the intended
project is publicly readable. Recheck visibility at release time. The gate
does no network lookup. It covers common GitHub, SSH, API and raw links.
It also flags `.local` emails and 16-hex GPG long key IDs, including unquoted
and `0x`-prefixed forms. Other hosts, disguised references and unknown
identifiers need manual review.
The upstream denylist is **public**, even though copies exclude it. Only use
markers safe to publish. Never submit sensitive identifiers to the repository.

Import-tool or bundle changes also require the separate bundle suite (Python 3.9+, Git, yq v4.44.3). Run in a tracked checkout; include newly added source files in the Git index before testing directory expansion:

```bash
yq -o=json '.' kit-manifest.yml > /tmp/ai-governance-manifest.json
KIT_MANIFEST_JSON=/tmp/ai-governance-manifest.json timeout 60s python3 -m unittest discover -s ci/bundle_tests -v
```

The import suite exercises disposable targets, preserves host sentinels, and checks the real manifest's selections. It does not apply a migration to an adopter. Before opening a PR also:

1. Run the checklist steps manually (grep, link checker, manifest review).
2. On GitHub Actions: push a branch and inspect workflow results.
3. Copy individual `run:` blocks from `.github/workflows/doc-hygiene.yml` into your shell if your environment has `bash`, `yq`, and `grep`.

Adopters choosing the AEP gate copy the validator and workflow together from one pinned revision (`usage/AEP_VALIDATION.md`). The import helper and its source snapshot follow ADR-0010; upstream-only catalog checks must not be transplanted into partial imports. Other gates retain the inline patterns in `usage/CI_STARTER_WORKFLOWS.md`. Review applicability/authority and completion evidence separately from declaration validation.

### Optional legacy finding comparator

Changes to `ci/ratchet_findings.py` or its documented report contract require:

```bash
timeout 60s python3 -m unittest discover -s ci/ratchet_tests -v
```

The suite invokes the real CLI with positive/negative reports, equal-count replacement,
scanner errors, revision/configuration/scope drift, malformed input and read-only checks.
Existing `doc-hygiene` runs these fixtures. This tests the comparator, not downstream
scanner coverage or actual agent effectiveness. No adopter workflow is activated.

### Doc Hygiene Checklist (tool-agnostic)

Complete all steps; record **PASS / FAIL** and any failed paths.

1. **Manifest paths** — In the upstream kit, every explicit catalog path exists and the import regression suite passes. In an adopter, verify only its declared selection against the recorded source SHA; do not require absent optional bundles.
2. **Navigation** — Follow the three entry links on the root README. Check that the homepage fragment opens the navigation heading. Use D5 in `ci/DOC_GATES.md` for new pages. The doc-hygiene regression runs offline Lychee on copied `usage/*.md` and the included CI and research indexes, and checks that every local Markdown target in all nine copied selections exists in that copy. Review remote references separately at the selected revision.
3. **Bundled cross-refs** — For each bundle (`minimal`, `standard`, `full`), every root-level `.md` file referenced from bundled `usage/*.md` is included in that bundle’s resolved path set (or the doc says “read from upstream kit repo only”).
4. **Provenance** — Import-target files under `constitution/`, `ci/`, `adr/`, `usage/`, `architecture/`, `governance/LOCAL_OVERLAY_TEMPLATE.md`, `AGENTS.md`, and `.github/copilot-instructions.md` include a Provenance banner in the first ~500 characters.
5. **Terminology** — New or changed acronyms in normative docs match `architecture/TERMINOLOGY_GLOSSARY.md` or are expanded on first use.
6. **Related Documents** — Significant new or changed docs include `## Related Documents` with valid paths.
7. **Import bundle change** — If `kit-manifest.yml` bundle composition changed: `usage/ADOPTION_BUNDLES.md` aligned and `CHANGELOG.md` entry under `[Import bundle change]`.

**Checklist output template** (paste into PR):

```markdown
## Doc Hygiene Checklist

- Date:
- Commit/PR:

1. Manifest paths: PASS / FAIL — notes:
2. Hub links: PASS / FAIL — notes:
3. Bundled cross-refs: PASS / FAIL — notes:
4. Provenance: PASS / FAIL — notes:
5. Terminology: PASS / FAIL — notes:
6. Related Documents: PASS / FAIL — notes:
7. Import bundle change: PASS / FAIL / N/A — notes:
```

Review scope also includes: ambiguous acronym usage per `architecture/TERMINOLOGY_GLOSSARY.md` and normative/advisory separation for `architecture/rag/` edits.

**Automation (kit repo):** CI job `doc-hygiene` covers checklist items 1–4 and the D5 error gate; `aep-advisory` and `adr-required` cover cross-cutting gates. Complete items 5–7 manually when not automated. See `usage/ENFORCEMENT_MATRIX.md`.

## Testing Quickstart

This section provides a concise reference for running tests in repositories that adopt this governance kit.

### Virtual Environment Setup

Before running tests, ensure you have a repository-local virtual environment:

```bash
# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
source .venv/bin/activate  # On Linux/macOS
# or
.venv\Scripts\activate     # On Windows

# Install dependencies
pip install -e .[dev]      # or pip install -r requirements-dev.txt
```

### Canonical Test Commands

Use these commands in order of preference:

1. **Make targets** (if available):

   ```bash
   make test              # Run all tests
   make test-unit         # Run unit tests only
   make test-integration  # Run integration tests only
   ```

2. **Repo-local virtual environment** (Python projects):

   ```bash
   .venv/bin/python -m pytest           # Run all tests
   .venv/bin/python -m pytest tests/    # Run specific directory
   .venv/bin/python -m pytest -v        # Verbose output
   ```

3. **Docker fallback** (if provided):
   ```bash
   docker compose run --rm test
   ```

### Important Notes

- **Never assume global pytest or global test runners.** Always use repo-local commands.
- **Check the project README or CONTRIBUTING.md** for project-specific test instructions.
- **Prefer make targets** when available—they provide a stable interface.

### For More Details

For detailed testing guidance, architecture gates, and enforcement principles, see:

- [usage/HOW_TO_USE_WITH_COPILOT.md](usage/HOW_TO_USE_WITH_COPILOT.md) — Test execution canonical path
- [usage/AI_PRODUCTIVITY_CALIBRATION.md](usage/AI_PRODUCTIVITY_CALIBRATION.md) — AI productivity phases and ledger (advisory)
- [ci/TEST_GATES.md](ci/TEST_GATES.md) — Test CI gates and principles
- [constitution/AI_ENFORCEMENT_DAILY.md](constitution/AI_ENFORCEMENT_DAILY.md) — Daily AI enforcement checklist

## Related Documents

- `.github/workflows/doc-hygiene.yml`
- `.github/workflows/aep-advisory.yml`
- `.github/workflows/adr-required.yml`
- `.github/workflows/doc-delta-advisory.yml`
- `.github/workflows/governance-waiver-advisory.yml`
- `usage/ADOPTION_ENFORCEMENT_CONTRACT.md`
- `usage/GOVERNANCE_WAIVERS.md`
- `usage/CI_STARTER_WORKFLOWS.md`
- `usage/ENFORCEMENT_MATRIX.md`
- `usage/PROACTIVE_TRIGGER_MAP.md`
- `usage/AI_PRODUCTIVITY_CALIBRATION.md`
- `ci/DOC_GATES.md`
