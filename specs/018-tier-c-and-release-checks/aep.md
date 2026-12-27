# AEP-018 · Tier C installation results and release documentation

**Autonomous Execution Plan · 27 December 2026 · Original execution followed by a bounded A-55 revision.**

[PR #114](https://github.com/rhemzal/AI_governance/pull/114) closed the AEP-017 publication record on
`91426ea25b7944b151af0306dad9fd1a3bf863c2`. The [signed release](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.2-manifest)
remains at `b677f8f77f38f4acc3fa61d4ab3c188e58f3d155`. This plan grants no release authority.

## A-55 revision 1

**READY.** The operator approved this follow-up after the original three attempts. Those attempts
remain recorded in [progress](progress.md). Start from `a8b5da3` on
`fix/018-tier-c-and-release-checks` with `main` at `51c914e` (#115).
R1-01 is complete. Keep the installer, importer, workflows and signed objects unchanged.

1. Reproduce the two false passes and one false rejection in disposable copies. A
   version label can point to an older release, an introductory pin can contradict
   the mapping, and a quotation in an earlier cut can block the active one.
2. Use the existing bundle tests, one mapping row and a short readiness declaration.
   Check the link destination offline. Remove duplicate current-pin guidance. Keep
   prepared cuts distinct from publications and preserve earlier release records.
3. Require both defects to fail with selection and filename. Allow the same retired
   instruction in history and reject it in the active cut. Replay all nine imports
   for the signed snapshot and its documentation follow-up. Run the operator
   rehearsal on the present and a simulated next cut, including wrong targets.
4. Update this plan, progress, ADR-0010, the changelog, versioning, readiness, audit
   and fix plan with the test change. Push the branch, open a follow-up PR, and
   merge the reviewed head only after green PR checks. Verify the resulting tree.

This revision allows one implementation and up to two evidence-based corrections
within that scope. Stop the affected step if exhausted. No tag, signing, release,
consumer, profile or local hook changes. The original declaration below records
the initial assignment. The follow-up PR carries the narrower declaration.

## Original local handoff

Start from the branch containing this plan. Read `AGENTS.md` and the matching overlay rows.
Record the actual commit, tree and worktree state. Recheck changes since `91426ea`.
Keep two reviewable commits in one pull request (PR), one per finding. Capture failing
and passing outputs with the tested revisions. Continue the other repair if one is blocked.
Use the existing test suites and PR record. No new framework, workflow or runtime dependency.
Changes under `ci/` trigger the [numbered decision check](../../.github/workflows/adr-required.yml).
Amend the relevant architecture decision records (ADRs) below in their respective commits.

### 1. [R1-01](../../usage/AUDIT_REPORT.md#r1-01--installer-exit-can-mislead-automation) · Propagate incomplete installation

At `91426ea`, a disposable switch preserving the old Cursor skill reported **one blocking
gap**, printed `done` and returned 0. The independent checker returned 1. Correcting the
skill made both the checker and saved acceptance return 0 without another switch.
This used stubbed projection and tool downloads with the real installer and checker.

Extend [the existing switch test](../../ci/gate_tests/test_install_opt_in_stack.py)
using the [old skill](../017-stable-manifest-1-0-2/fixtures/governed-work-v1.0.1-SKILL.txt)
plus a host sentinel in `.cursor/skills/governed-work/SKILL.md`. Use a private temporary
home and the existing disposable adopter. Stage only the intended test and installer edits
before running fixtures that clone the index. Verify the clone runs the edited bytes.

| Public operation | Required observation |
| --- | --- |
| First upgrade call | Exit 0 for staging. Active bytes unchanged. Review the report and inventory `.next` before switching. |
| `--switch-snapshot` with that stale skill | The reviewed tree activates once. Preserve the old tree in `.prev`, report, local edits, deletions, modes and skill. The checker blocks, the installer returns its nonzero status and prints no success banner. Tell the operator that activation occurred and how to finish safely. |
| Manual recovery | In the fixture only, align every path, version and full pin commit. Preserve the sentinel. From the adopter root run the source checkout's `check-opt-in-stack.sh` and `bash ci/run_task_acceptance_check.sh` with the saved command and no override. Both pass without another switch or automatic rollback. |
| Full install and `--stack-only` | Both propagate a blocking check. A complete host with only advisory profile gaps succeeds by default. Keep strict mode opt-in. Preserve earlier gate and acceptance failures, bootstrap, import-only and staging semantics. |

Fix the swallowed status in [verify_stack](../../governance/experimental/spec_gates/install-opt-in-stack.sh).
Preserve Bash error handling for each earlier command. Avoid wrapping the whole function
in a conditional that disables `errexit`. Keep the checker as the sole authority.
The existing `_install_stack_twice` fixture accepts 0 with a missing virtual environment
and a non-executable verifier. Keep its host-owned skill bytes intact. Make the positive
fixture complete and expect failure for a preserved invalid skill. Keep explicit failing
cases, idempotency and host-preservation assertions. Prove a failing boundary gate or
saved acceptance command still stops the installer even when the final checker would pass.
Never stub the final checker.

### 2. [A-55](../../usage/AUDIT_REPORT.md#a-55--signed-copies-still-describe-the-candidate-pin) · Check the documents an adopter receives

A fresh import and `--check` passed for all nine selections on both revisions.
All four `standard` combinations and `full` copied three candidate documents from the tag
and three corrected documents from `91426ea`. The four `minimal` combinations omitted them.
The [manifest](../../kit-manifest.yml) is identical. Leave the signed bytes intact.

Extend [RealManifestTests](../../ci/bundle_tests/test_import_bundle.py) at the point where
the destination exists. Read the actual copied `CHANGELOG.md`, `VERSIONING.md` and
`usage/RELEASE_READINESS.md`. Keep `import_bundle.py --check` about copy integrity.

- For release checks, read `KIT_RELEASE_TAG` from the operator independently of the files.
  Require a versioned changelog section outside Unreleased, one matching version row with
  schema 1.0 and consistent guidance in readiness. Use a short positive format for the
  active entries. A prepared snapshot can identify its target and point to GitHub Releases
  for verification. Keep the actual publication date, final commit and Latest confirmation
  for the follow-up. Never predict a successful publication or embed a commit's own SHA.
  Keep `v1.0.2-manifest` as the published pin throughout this repair.
- Fail on a missing or contradictory active entry, a candidate-only target or a direction
  to use an older pin for this cut. Name the selection and file. Check absence on minimal.
  Allow previous versions, dated audit history, A-55 explanations and unrelated Unreleased
  entries. Avoid a global word ban or a general Markdown parser.
- Exercise a future snapshot and individually corrupted copies in normal continuous
  integration (CI) without a network, tag history or release variable. In release mode,
  reject an empty target. Require the operator to supply one in the documented pre-sign
  command. An ordinary development run cannot authorize signing.
- Once, run the **new** check on disposable imports of both known revisions above with the
  same target. Require five historical failures, four correct omissions and nine correct
  outcomes on the newer source. Keep Git history out of permanent fixtures. Record this as
  prevention on the branch. A-55 remains a limitation of the signed 1.0.2 copies.

From the kit root, use mikefarah yq 4.44.3 and the two
[release checks](../../usage/RELEASE_READINESS.md#signing-required-for-stable-tags-after-v100-manifest).
Supply the intended `KIT_RELEASE_TAG` externally for the rehearsal. Repeat with a
deliberately wrong tag and require a diagnostic failure.
Keep deliberate failures outside the normal green run. Report commands, actual results,
commit and tree, skips, limitations and the last CI run in the PR. Fixture success
does not establish a native editor session or a live installation.

## Original execution declaration

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Make the Tier C installer propagate a failed completeness check and catch contradictory release guidance in copied bundles before signing.",
  "discovery": [
    "HIGH risk. Automation relies on the installer exit status and adopters rely on signed snapshots. Both observations are reproducible at the baselines above.",
    "The checker and the importer already serve different purposes. Keep their public contracts and place regression checks in the existing suites."
  ],
  "risk": "HIGH",
  "scope": {
    "paths": [
      "governance/experimental/spec_gates/install-opt-in-stack.sh",
      "ci/gate_tests/test_install_opt_in_stack.py",
      "governance/experimental/spec_gates/OPT_IN_STACK.md",
      "adr/ADR_0017_Opt_In_Stack_Installer_Template.md",
      "ci/bundle_tests/test_import_bundle.py",
      "usage/RELEASE_READINESS.md",
      "adr/ADR_0010_Safe_Bundle_Import.md",
      "usage/AUDIT_REPORT.md",
      "usage/FIX_PLAN.md",
      "CHANGELOG.md",
      "VERSIONING.md"
    ],
    "allowed_effects": [
      "After the operator assigns implementation, edit and test on the task branch using disposable Git projects and private temporary homes.",
      "Commit and push to the assigned branch and update its PR when authorized in the handoff."
    ],
    "approval_required": [
      "Merge, push to main, change a tag or GitHub Release, sign or publish, modify real adopter projects, credentials or user profiles."
    ]
  },
  "steps": [
    {
      "paths": ["ci/gate_tests/test_install_opt_in_stack.py", "governance/experimental/spec_gates/install-opt-in-stack.sh"],
      "action": "Reproduce the masked status, add the failing switch and stack-only cases, then propagate the checker status. Verify recovery and the positive controls.",
      "reason": "Completing the switch and completing the installation are separate outcomes."
    },
    {
      "paths": ["governance/experimental/spec_gates/OPT_IN_STACK.md", "adr/ADR_0017_Opt_In_Stack_Installer_Template.md"],
      "action": "Amend ADR-0017 and document exit, retained state and recovery in the installer guide.",
      "reason": "Operators must know which steps are safe to repeat."
    },
    {
      "paths": ["ci/bundle_tests/test_import_bundle.py", "usage/RELEASE_READINESS.md", "VERSIONING.md", "adr/ADR_0010_Safe_Bundle_Import.md"],
      "action": "Add the copied-document checks and controls, document the pre-sign command and separate snapshot guidance from publication records. Amend ADR-0010 to preserve the scope of byte verification.",
      "reason": "The frozen tag passes import verification even when its active version guidance is wrong."
    },
    {
      "paths": ["CHANGELOG.md", "usage/AUDIT_REPORT.md", "usage/FIX_PLAN.md"],
      "action": "Record separate evidence and remaining limits for both findings and add an Unreleased entry. Verify the combined diff and the last PR revision.",
      "reason": "Keep historical observations attributable to their original commits."
    }
  ],
  "verification": [
    {
      "command": "bash -n governance/experimental/spec_gates/install-opt-in-stack.sh && timeout 150s python3 -B -m unittest -v ci.gate_tests.test_install_opt_in_stack ci.gate_tests.test_tier_c_profile",
      "expected": "All applicable installer and checker regressions pass, including the new failure, recovery and advisory controls."
    },
    {
      "command": "Run the bundle commands above and replay the copied tag with the new check.",
      "expected": "The full matrix passes on the repaired source. The old signed copies fail precisely in the five affected selections."
    },
    {
      "command": "git diff --check 91426ea && git diff --exit-code 91426ea -- kit-manifest.yml && timeout 60s python3 -B -m unittest ci.gate_tests.test_local_links",
      "expected": "Clean diff and links. Unchanged manifest. Inspect the final PR checks and account for skips."
    }
  ],
  "acceptance": [
    "A blocking final check prevents success and the completion banner. Manual recovery succeeds without a second switch. Existing safe and advisory paths retain their behavior.",
    "The pre-sign check uses the intended tag and actual copied documents. Negative controls fail and historical references alone pass. No earlier release is rewritten.",
    "The task record distinguishes tested branch behavior, historical limitations and work reserved for a future release."
  ],
  "blocking_questions": [],
  "budget": {
    "max_repair_attempts": 3,
    "on_exhaustion": "Stop the affected repair. Report the first failing command, evidence, remaining criterion and smallest next decision. Continue independent checks."
  },
  "doc_delta": "Update the installation and release instructions, existing decision records, changelog and findings. Keep defaults and manifest 1.0 unchanged."
}
```

## Related Documents

- [Open findings and historical release decisions](../../usage/FIX_PLAN.md#release-state-2026-12-26)
- [Installation completeness](../../governance/experimental/spec_gates/OPT_IN_STACK.md#installation-completeness)
- [Release readiness](../../usage/RELEASE_READINESS.md) and [version mapping](../../VERSIONING.md#current-release-mapping)
- [AEP-017 publication evidence](../017-stable-manifest-1-0-2/progress.md#publication)
