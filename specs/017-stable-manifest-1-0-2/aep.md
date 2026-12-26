# AEP-017 · Stable manifest 1.0.2 candidate

**Autonomous Execution Plan · 26 December 2026 · READY for candidate preparation.**
The current signed release is [`v1.0.1-manifest`](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.1-manifest).
The proposed tag is `v1.0.2-manifest`. Keep manifest version `1.0`.
This plan grants no signing, publication or merge authority.
Repair basis: `b032df9dacc03e569696e65cc82667c75cd231f5`.

## Local coordinator handoff

While blocked, inspect [the four open rows](../../usage/FIX_PLAN.md#release-blockers-2026-12-25)
and [AEP-016](../016-installation-integrity/aep.md). Check available tools, Git history
and existing tags read-only. Continue the repairs within their own mandate.
Do not start a release cut on the audited `933ea57` tree.

**Resume from evidence.** Once P0.1–P0.4 each have a tested fix, inspect
the patch and its before/after controls. Record the repair commit, tree and
evidence links. If any row is open, keep HOLD and name the missing observation.
Otherwise declare READY for candidate preparation in the task record before
editing. On a separate release-prep branch based on that revision, update
the heading and declaration together, clear `blocking_questions`, add the
verified basis and rerun the validator. Keep independent work moving while
the repair PR is reviewed. Reconcile with main before proposing a final cut.

```bash
git status --short --branch
git rev-parse HEAD 'HEAD^{tree}'
git tag --list 'v1.*-manifest'
env -u PR_BODY python3 -I ci/validate_aep.py < specs/017-stable-manifest-1-0-2/aep.md
```

Check the remote tags and published releases as well. If the proposed tag
or release already exists, verify its target and state before any further
action. Never move or reuse a tag.

## 1. Prepare the candidate

- Review `git diff --stat v1.0.1-manifest..HEAD` and the actual consumer
  changes. Freeze feature work for this cut. Reconsider the proposed
  version if the bundle contract changes.
- In [CHANGELOG](../../CHANGELOG.md), separate the candidate changes from
  later work. Cover D5 navigation, the read-only trial, public neutrality,
  bundle contents, upgrades of Spec Kit, Superpowers and spec-gates, profile
  checks, recovery and the four repairs. Explain what an existing user of
  each tier must do. Describe the hook integrations as experimental.
- Update [VERSIONING](../../VERSIONING.md) and [release readiness](../../usage/RELEASE_READINESS.md)
  with the **candidate** state. Keep the published pin accurate. Leave all
  historical entries intact. Use the actual cut date when known. Record
  the final commit outside the commit it identifies.
- Keep the default `standard`, G2, CM0 and Tier A. Do not change
  `kit-manifest.yml`, add tools to the kit or enable integrations by default.

## 2. Verify a clean, committed revision

Use a clean Linux checkout of the candidate. Verify the pinned versions in
the checked-out source. The starting pins are Spec Kit CLI 1.5.1, Superpowers
7.1.0 and spec-gates 0.7.1. Make the expected Spec Kit environment available
under `.tools/specify-venv/` for the running-workflow test. Use mikefarah yq 4.44.3 for these commands.
Run from the root with a non-interactive shell and capture per-suite logs.

```bash
set -euo pipefail
check_clean() {
  local pending
  git diff --exit-code HEAD --
  pending=$(git status --porcelain=v1 -uall -- . ':(exclude).tools/specify-venv/**')
  test -z "$pending"
}
check_clean
git rev-parse HEAD 'HEAD^{tree}'
old=$(git rev-parse --verify 'v1.0.1-manifest^{commit}')
test "$old" = "bca99da0ee8b33d6b3c75b353beead84637d78eb"
git diff --exit-code "$old" HEAD -- kit-manifest.yml
(
  manifest=$(mktemp)
  trap 'rm -f "$manifest"' EXIT
  yq -o=json '.' kit-manifest.yml > "$manifest"
  timeout 60s python3 -m unittest discover -s ci/tests -v
  timeout 150s bash ci/kit_maintenance_acceptance_cmd.sh
  KIT_MANIFEST_JSON="$manifest" timeout 60s python3 -m unittest discover -s ci/bundle_tests -v
  timeout 60s python3 -m unittest discover -s ci/ratchet_tests -v
  timeout 60s python3 -m ci.check_bundle_neutrality --source . --manifest-json "$manifest" --bundles full
)
timeout 60s python3 -I -B research/experiments/agent-continuity/tier_c_stop_probe.py
check_clean
```

Diagnose the first failure. Run unaffected checks separately if this block
stops early. Record skips and exclusions explicitly. The baseline count of
357 is historical. Check that the new regressions actually ran.

## 3. Exercise the release as an adopter

| Check        | Evidence required for this candidate                                                                                                                                                                                                                                                                                                                                                                       |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Distribution | Run all nine selections from the [baseline table](../../usage/AUDIT_REPORT.md#tier-c-pre-release-audit-2026-12-25). Verify fresh copies, staged upgrades from the signed pin and local guide links. Check both licenses, neutrality, excluded ledgers, file modes and current counts. Preserve local edits and deletions in the conflict control. Recheck public metadata for all reviewed GitHub targets. |
| Real Tier C  | In a disposable, isolated Git project with its own home, run the reviewed installer with real pinned tools and signature checks. Exercise a clean install, the two-call upgrade on a separate old copy, and recovery. No mocks or download skips for this evidence.                                                                                                                                        |
| Acceptance   | Use a real local test command. Keep the command fixed, introduce one known bad output, observe failure through the installed wrapper, restore correct output and observe success. Check native results, evidence and the checker summary after each relevant transition.                                                                                                                                   |
| Audit        | Follow the [release playbook](../../usage/AUDIT_PLAYBOOK.md) for Steps 1–5. Record Waves 0–7 coverage, limitations and at least three distinct drift controls before Wave 8. Include all four AEP-016 results. Resolve every open High finding.                                                                                                                                                            |
| Review       | Match local results and required GitHub jobs to the exact candidate tree. Inspect skipped steps and compare the PR head, tested merge tree and final main. Rerun affected checks after any change.                                                                                                                                                                                                         |

For the isolated trial, record the candidate SHA, disposable project, scope
and test command before installation. Use a committed sample function and
test such as `python3 -m unittest -v test_release_fixture`. Exercise the
[playbook](../../usage/FULL_OPT_IN_ADOPTION_PLAYBOOK.md) with the matching
source revision. Preserve test output outside the project. Destroy only the
trial resources you created. Missing prerequisites or an untested real
install leave the decision on HOLD. Do not change a real project or user
profile to obtain evidence.

The six offline Stop decisions exercise the adapter contract. Report native
IDE observations separately. [AEP-014](../014-copilot-continuity/aep.md)
observed allowance after completion. A live recovery after a block remains
unproven. No new model benchmark is required for this cut.

## 4. Decision and maintainer handoff

Record **HOLD** with failed or missing criteria, or **READY FOR SIGNING**
with the reviewed main commit, tree, environment, commands, results, logs,
known limits and draft release notes. The latter requires a clean release
audit, verified adoption checks and a matching final main tree. On a branch
awaiting merge, report the candidate checks separately and keep the final
decision pending. Stop here under the preparation mandate.

Only a separately authorized maintainer may proceed. Create a signed annotated
tag at that exact commit under the [signing policy](../../usage/RELEASE_READINESS.md).
Use `git tag -v v1.0.2-manifest` or the policy's Sigstore equivalent locally.
Verify the signature, peeled commit and tree before pushing the single tag.
Confirm the remote target, repeat Wave 8 on the exact tag and resolve any
discrepancy before publishing a stable GitHub Release. Verify the public
release, then record the actual pin, date and evidence through a follow-up
change. Never publish key identities, private paths or adopter identifiers.
A GitHub About edit is independent of the release decision.

## Execution declaration

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Qualify one stable v1.0.2-manifest candidate on the unchanged 1.0 contract and deliver an evidence-backed release decision.",
  "discovery": [
    "HIGH risk. A stable tag becomes a downstream dependency. The 25 December audit found four open failures despite 357 existing passing tests.",
    "The previous signed pin is v1.0.1-manifest. Review the current main tree, active tags, release status and AEP-016 evidence before promoting the plan."
  ],
  "risk": "HIGH",
  "scope": {
    "paths": [
      "specs/017-stable-manifest-1-0-2/aep.md",
      "CHANGELOG.md",
      "VERSIONING.md",
      "usage/RELEASE_READINESS.md",
      "usage/AUDIT_REPORT.md",
      "usage/FIX_PLAN.md"
    ],
    "allowed_effects": [
      "Read-only preflight now. After the repair evidence is accepted under the assignment, prepare release documentation on a separate branch and test disposable copies within the assigned environment."
    ],
    "approval_required": [
      "Remote writes outside the assignment, merge, changes in real projects, global installs, signing, tag push, GitHub Release publication or repository settings changes."
    ]
  },
  "steps": [
    {
      "paths": ["specs/017-stable-manifest-1-0-2/aep.md","usage/AUDIT_REPORT.md","usage/FIX_PLAN.md"],
      "action": "Match all four repair controls to the tested repair revision. Record the baseline, unresolved items and readiness decision.",
      "reason": "A passing suite alone previously missed the failures."
    },
    {
      "paths": ["CHANGELOG.md","VERSIONING.md","usage/RELEASE_READINESS.md"],
      "action": "Prepare dated candidate notes, upgrade instructions and mapping. Keep the published stable pin accurate until publication.",
      "reason": "Consumers must be able to distinguish a candidate from the current signed release."
    },
    {
      "paths": ["specs/017-stable-manifest-1-0-2/aep.md","usage/RELEASE_READINESS.md","usage/AUDIT_REPORT.md","usage/FIX_PLAN.md"],
      "action": "Execute the release audit, disposable Tier C trials and all nine upgrade checks. Recheck the final candidate tree and prepare the maintainer handoff.",
      "reason": "Only tested content with resolved blockers can be recommended for signing."
    }
  ],
  "verification": [
    {
      "command": "git diff --exit-code bca99da0ee8b33d6b3c75b353beead84637d78eb HEAD -- kit-manifest.yml",
      "expected": "The candidate retains the reviewed schema and selections. Resolve any difference before continuing."
    },
    {
      "command": "Run the candidate commands and the release matrix in this plan.",
      "expected": "Independent clean-install and upgrade evidence, no unresolved high finding and all required checks accounted for."
    },
    {
      "command": "git rev-parse HEAD 'HEAD^{tree}'",
      "expected": "The tested commit and tree are recorded. Reconcile any post-review change before a signing recommendation."
    }
  ],
  "acceptance": [
    "AEP-016 has four verified repairs. The exact candidate meets the release checklist with recorded limitations.",
    "The handoff specifies HOLD or READY FOR SIGNING, a reviewed commit and tree, and the remaining maintainer actions. No unapproved publication."
  ],
  "blocking_questions": [],
  "budget": {"max_repair_attempts":3,"on_exhaustion":"Keep the release on hold. Report the first failing check, tested tree, evidence, remaining work and owner."},
  "doc_delta": "Prepare accurate candidate metadata and audit coverage. Record a published pin only after independent verification of the signed tag and release."
}
```

## Related Documents

- [Candidate progress](progress.md)
- [Maintainer audit ledger](../../usage/AUDIT_REPORT.md)
- [Import and re-adoption](../../usage/HOW_TO_IMPORT.md#re-adoption)
- [Development checks](../../DEVELOPMENT.md)
- [Evidence and task outcomes](../../usage/AI_RUN_EVIDENCE.md)
