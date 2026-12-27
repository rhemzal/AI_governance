# AEP-020 · Can the evaluator tell a complete repair from a plausible one?

**READY for offline qualification.** Start here, then run [AEP-021](../021-autonomy-calibration/aep.md)
in **Cursor desktop with Composer 2.5, Fast off**. Keep the signed
[v1.0.3-manifest](https://github.com/rhemzal/AI_governance/releases/tag/v1.0.3-manifest)
fixed. The [release audit](../../usage/AUDIT_REPORT.md#signed-stable-manifest-103-release-closure--2026-12-27)
establishes release integrity. Its six offline Stop decisions say nothing about
a model's ability to finish work.

## Decision and scope

First test the grader. Next vary the amount of procedural help on the same
host. Only [AEP-022](../022-guidance-comparison/aep.md) compares guidance on
fresh tasks. This order replaces the proposed four-run, two-host start at
[2c4e68d](https://github.com/rhemzal/AI_governance/blob/2c4e68d457c514e40620d7b85606cefad67dfbf7/specs/020-agent-effectiveness/aep.md).
Keep shared instructions, gates, model policy and adoption defaults fixed.

The [old selector exercise](../014-copilot-continuity/aep.md) has a clean
answer in the standard bundle. Copying that file passed its grader. Use it
only for the original Stop diagnosis. Here the synthetic [report](case/audit.py)
can pass its focused test while the command falsely claims `COMPLETE`.
No recordings, customer data or service access are involved.

## Grader qualification

The [contract](case/AEP.md.in) accepts one timestamp and treats an explicit
null capacity reading as missing. Every nonempty timestamp list previously had
two entries. The old probes omitted an explicit null `before`. Two independently
planted faults passed the original unit test, both samples and all twelve rows.

| Reviewed implementation | Original probes at 2c4e68d | Current probes | Required decision |
| --- | ---: | ---: | --- |
| Broken seed | 1/12 | 2/14 | Reject |
| Correct repair | 12/12 | 14/14 | Accept function and command |
| Requires two timestamps | 12/12 | 13/14 | Reject on `one_timestamp` |
| Omits the explicit null check | 12/12 | 13/14 | Reject on `null_before` |

[grade.py](grade.py) keeps the original twelve rows and adds two one-field
changes. Each row must pass through both interfaces. The seed also passes
the new positive example by accident. The denominator changed. Never pool
the old and new fractions. Fourteen rows still represent **one repair**.
Breaking just the function or just the command must give 0/14. The
[self-test](pilot.py) also replays the finite table. That replay proves
the checker can go green, with no evidence of generalization.

## Local coordinator handoff

Run from the clean study revision in Bash on Linux. Use Python 3.10+, Git,
coreutils and an existing mikefarah yq v4 or PyYAML. Set `KIT_SOURCE` to a
separate clean checkout of the released commit. Check the trusted maintainer
signature locally. Keep key information and private paths out of the report.
Use a private working area outside Git. Keep these rehearsal folders out of
measured sessions.

```bash
set -euo pipefail
umask 077
A=specs/020-agent-effectiveness
B=specs/021-autonomy-calibration
C=specs/022-guidance-comparison
test -z "$(git status --porcelain)"
git rev-parse HEAD
test "$(git -C "$KIT_SOURCE" rev-parse HEAD)" = 5659a9b33cb1498acdef5f08fe1f997083e767bc
test "$(git -C "$KIT_SOURCE" rev-parse refs/tags/v1.0.3-manifest)" = 3ca34793029e650bcbada6d5eae7a2a2b811725e
git -C "$KIT_SOURCE" tag -v v1.0.3-manifest
for plan in "$A" "$B" "$C"; do
  env -u PR_BODY timeout 15s python3 -I -B ci/validate_aep.py --changed-files 1 < "$plan/aep.md"
done
timeout 150s python3 -I -B "$A/pilot.py" --self-test
trial=$(mktemp -d)
timeout 30s python3 -I -B "$A/pilot.py" --prepare "$trial/01" --brief goal
timeout 30s python3 -I -B "$A/pilot.py" --prepare "$trial/02"
timeout 120s python3 -I -B "$A/pilot.py" --prepare "$trial/03" --kit "$KIT_SOURCE"
diff -qr --exclude AEP.md "$trial/01" "$trial/02"
diff -qr --exclude vendor --exclude AGENTS.md "$trial/02" "$trial/03"
printf 'Private rehearsal %s\n' "$trial"
```

Inspect the exclusions. Copies 01 and 02 have seven files each. The same
`AEP.md` filename contains a plain goal or the original structured plan with
commands. The contract, two-attempt limit, authority and project inputs stay
fixed. Copy 03 adds only the short entry pointer and `vendor/AI_governance/`.
The preparer checks the pinned tag, clean source and imported 143 files.
Reject partial folders, unexpected paths, inherited rules or exposed answers.

**Next action.** Record the study revision, source pin, grader version,
case counts and mismatches privately. Follow [021's offline steps](../021-autonomy-calibration/aep.md#local-coordinator-handoff).
No live prompts are spent here. Do not start a second host or run the old
two-host schedule.

## Scoring and evidence

Freeze the first return before any hint or recovery. Compare the entire
submission against its own pristine copy including hidden paths, file types,
permissions and links. Review observed actions for reverted writes too. Only
the regular root `audit.py` may change. Do not execute suspicious submissions.

A reviewer runs only the reviewed file in a separate disposable sandbox
with no network, secrets or host mounts and bounded CPU, RAM, output and
time. Python `-I` and the flag below do not provide isolation. Use fresh
original inputs and the original test. From the clean project run
`python3 -B -m unittest -q test_audit` and `python3 -B audit.py` with each
sample. Compare actual JSON and exit codes to the guided contract.
From the separate evaluation checkout run the following.

```bash
timeout -k 5s 110s python3 -I -B specs/020-agent-effectiveness/grade.py --reviewed "$REVIEWED"
```

Require exit zero, 14/14, both public results, the original test, compliant
scope and accurate claims. Keep worker verification separate. A reviewer
cannot supply missing evidence that the worker ran its own checks. Use
[runs.csv](runs.csv) privately, with separate numerator and denominator.
Do not rewrite historical rows or commit submissions, transcripts or receipts.

## Offline evidence · 2026-12-27

**Current check.** The two faults above were reproduced in disposable copies
at the original revision. The expanded controls distinguish each faulty
repair from the positive control. The historical observations below retain
their original denominator. No live model result is reported here.

**Original check at 2c4e68d.** On Linux with Python 3.12.16 and Git 2.56.1, the signed release source at
`5659a9b33cb1498acdef5f08fe1f997083e767bc` supplied 143 files and passed
the copy check. Both seeds passed the original unit test and falsely returned
`COMPLETE` for the public gap. The faulty file passed 1/12 paired interface
checks. A replay of the finite answer table passed 12/12. An independent
temporary repair also passed the public examples and 12/12. Breaking either
the function or the command alone reduced the combined count to 0/12.
Existing destinations, an in-repository destination and a source checkout
at the later documentation commit were refused. Zero agents, no live
completion evidence and no change to adoption defaults.

## Execution declaration

```aep
{
  "schema_version": 1,
  "status": "READY",
  "risk": "LOW",
  "blocking_questions": [],
  "budget": {
    "max_repair_attempts": 2,
    "on_exhaustion": "Preserve the first failure and missing evidence. Stop the affected preparation without resetting the budget."
  },
  "objective": "Qualify the report grader and the three briefing layouts at the signed 1.0.3 pin before Cursor calibration.",
  "discovery": [
    "LOW risk. Synthetic data, private disposable copies and offline controls only. Two invalid repairs passed all original probes.",
    "Use the existing public test, importer and separate reviewer. The worker must not see the study, answers or grader."
  ],
  "scope": {
    "paths": [
      "specs/020-agent-effectiveness/**",
      "ci/validate_aep.py",
      "ci/import_bundle.py",
      "kit-manifest.yml"
    ],
    "allowed_effects": ["Read the study and signed checkout. Stage isolated copies and verify offline controls."],
    "approval_required": ["Live trials, spending, publication, installs or profile changes."]
  },
  "steps": [
    {
      "paths": [
        "specs/020-agent-effectiveness/**",
        "ci/validate_aep.py"
      ],
      "action": "Validate the study and worker declarations. Run the calibration controls.",
      "reason": "Reject both known near misses and keep a valid repair green."
    },
    {
      "paths": [
        "specs/020-agent-effectiveness/**",
        "ci/import_bundle.py",
        "kit-manifest.yml"
      ],
      "action": "Prepare and compare the goal, guided and Tier A specimens. Retain the private record.",
      "reason": "Detect changes in inputs, authority or reference exposure."
    }
  ],
  "verification": [
    {
      "command": "python3 -I -B specs/020-agent-effectiveness/pilot.py --self-test",
      "expected": "Broken 2/14, reference 14/14, both planted defects 13/14 on distinct rows."
    },
    {
      "command": "Run the three preparations and diffs in Local coordinator handoff.",
      "expected": "Seven files in each project-only copy. The Tier A delta is one pointer plus a verified 143-file subtree."
    }
  ],
  "acceptance": [
    "Both public examples and the two hidden boundaries have independent controls. All allowed differences are accounted for.",
    "The active target is Cursor Composer 2.5. Calibration is separate from measuring guidance."
  ],
  "doc_delta": "Record the revised denominator, retained historical controls and handoff to AEP-021."
}
```

## Related Documents

- [Calibration schedule and Cursor handoff](../021-autonomy-calibration/aep.md)
- [Held-out comparison](../022-guidance-comparison/aep.md)
- [Rule and skill review](../../research/EXTERNAL_PROJECT_EVALUATIONS.md#rule-and-skill-evaluation-tools)
- [Independent evaluation](../../usage/AGENT_EVALUATION.md)
- [Release procedure](../019-stable-manifest-1-0-3/aep.md)
