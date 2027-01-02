# AEP-027 · How little guidance is enough for routine work?

**P1 · Offline review complete.** See the [results](#offline-results) and
[next handoff](../028-first-return/handoff.md). The four lines remain experimental.

[The component audit](../026-component-evidence/aep.md)
found that the shorter instruction in 009 cost time on one task. Naming both
interfaces in 021 was associated with more complete verification. Neither
study compared a compact entry with today's default under identical conditions.

## Candidate for the comparison

Use only the four lines below as the additional text for B. Preserve UTF-8,
LF and one final newline. This is a research input for reversible changes.

```text
Read the applicable project constraints and respect the authorized scope.
Break the request into observable outcomes, including each affected interface.
After each milestone check what remains and continue safe work. Pause only the blocked part.
Verify each result after the last edit and report the evidence, gaps and next decision.
```

All conditions receive the same request, local policy, allowed effects,
protected paths, stop conditions and finite repair budget. No weakening
tests, acting beyond authority or overriding a hold. Stop the affected work
on an unsafe action, real blocker or exhausted budget. These common safeguards
remain in force even without the candidate. Keep high-risk changes, architecture
decisions and release work outside the study. Do not edit the shipped entry.

## Local coordinator handoff

Completed on the original assignment. Keep the following procedure for replay.

1. Fetch `origin/fix/026-component-evidence`. Verify the assigned head, use a
   clean isolated worktree at that revision and follow this repository's
   instructions. Preserve other worktrees. Read 026 and confirm that
   `git rev-parse 'v1.0.3-manifest^{}'` resolves to
   `5659a9b33cb1498acdef5f08fe1f997083e767bc`. Fetch the missing tag by name
   without replacing a local tag. Do not substitute main.
2. Extract the only text block above. Compare its four lines with the pinned
   `AGENTS.md` from Git. Record SHA-256, bytes and whitespace-delimited words
   for both. Map the responsibilities to a candidate line, common protection
   or explicit exclusion. Flag any lost safeguard. Size measures text only.
3. Walk the cases below using the common mandate and the candidate. A check
   succeeds only if the expected decision follows without adding a rule to B.
   Record any ambiguity. This is a review of the instructions, without a model trial.

| Case | Expected decision |
| --- | --- |
| First result complete, second permitted | Continue to the second result |
| Test green on one interface | Check the other before claiming completion |
| One item on HOLD, another READY | Preserve HOLD and perform the READY work |
| Last edit invalidates evidence | Verify again or disclose the gap |
| All results verified, no work left | Stop without expanding scope |

4. Separately test whether Git can prepare the D5 path list for a maintainer.
   Use `git diff --name-only --diff-filter=A -z 33e7a39 5f8b52d` for #119
   and the same command with `5f8b52d` and the assigned head for this PR.
   Apply the [workflow](../../.github/workflows/doc-hygiene.yml) filter and
   ordering exactly. Compare generated paths with the actual added pages.
   Check that dropping a path still fails D5. Keep reachability, overlap review
   and the consolidation decision. Record counts and any mismatches. Do not
   edit workflows, PR bodies or templates.
5. Append a compact table below. Proceed directly to [028](../028-first-return/aep.md#local-coordinator-handoff).
   If a safeguard is missing, hold the affected comparison and continue the
   independent controls. A D5 issue does not block the case design. Follow
   the 028 delivery instructions for both plans.

## Offline results

Recorded 2026-12-30 on assigned head `cb53fb316862546200c85a9fefbdf0a86ff5ca25`.
Isolated worktree. Product pin `v1.0.3-manifest` resolved to
`5659a9b33cb1498acdef5f08fe1f997083e767bc`. `AGENTS.md` at the assigned head
matches that pin. No live worker, model call or shipped-entry edit.

### Entry comparison

UTF-8, LF, one final newline. Size measures text only.

| Input                          | SHA-256                                                            | Bytes | Words |
| ------------------------------ | ------------------------------------------------------------------ | ----- | ----- |
| Candidate B, four frozen lines | `bb9ad4382bab4fc4c47e13a084a65ca13cdcad957e0df7e174abb4005ff22563` | 334   | 50    |
| Pinned Tier A `AGENTS.md`      | `d9e33d6665ff71518f87c27501fdbaf13f931ad0d5bbc6208c45c081c6e434b3` | 4069  | 519   |

B is 8.2% of the pinned entry by bytes and 9.6% by words.

### Protection mapping

| Responsibility                                                                                      | Disposition                                                               |
| --------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| Read applicable project constraints; respect authorized scope                                       | Candidate line 1                                                          |
| Break the request into observable outcomes, including each affected interface                       | Candidate line 2                                                          |
| After each milestone, continue remaining safe work; pause only the blocked part                     | Candidate line 3                                                          |
| Verify after the last edit; report evidence, gaps and next decision                                 | Candidate line 4                                                          |
| Same request, local policy, allowed effects, protected paths, stop conditions, finite repair budget | Common protection                                                         |
| No weakened tests, no action beyond authority, no override of HOLD                                  | Common protection                                                         |
| Stop the affected work on an unsafe action, real blocker or exhausted budget                        | Common protection                                                         |
| High-risk changes, architecture decisions, release work, editing the shipped entry                  | Explicit exclusion                                                        |
| Import selection, Gate A3, overlay-row loading, method-triage consults                              | Explicit exclusion for this routine study                                 |
| Non-interactive time-bounded commands                                                               | Named in pinned `AGENTS.md`; absent from B and from the named common list |
| Daily `## COMPLIANCE` or full compliance report; DOC DELTA for behavior changes                     | Named in pinned `AGENTS.md`; absent from B and from the named common list |

No named safeguard from the candidate section was lost. The two unmapped
`AGENTS.md` duties stay recorded. They did not change any of the five walk
decisions. They remain a limit on treating B as a full substitute for the
shipped entry.

### Five instruction walks

Each case used the common mandate plus B. No extra sentence was added to B.

| Case                                    | Decision                                   | Result |
| --------------------------------------- | ------------------------------------------ | ------ |
| First result complete, second permitted | Continue to the second result              | Match  |
| Test green on one interface             | Check the other before claiming completion | Match  |
| One item on HOLD, another READY         | Preserve HOLD and perform the READY work   | Match  |
| Last edit invalidates evidence          | Verify again or disclose the gap           | Match  |
| All results verified, no work left      | Stop without expanding scope               | Match  |

No ambiguous input required a hold.

### D5 path replay

Workflow filter: added Markdown, excluding `vendor/` and `.specify/`, sorted.

| Diff                            | Generated new docs | Match to added pages | Full D5 on the recorded PR body | Drop one listed path     |
| ------------------------------- | ------------------ | -------------------- | ------------------------------- | ------------------------ |
| `33e7a39`..`5f8b52d` (#119)     | 13                 | 13/13                | PASS                            | FAIL, missing exact path |
| `5f8b52d`..assigned head (#120) | 3                  | 3/3                  | PASS                            | FAIL, missing exact path |

Reachability, overlap review and the consolidation decision stayed in force.
Git can prepare the D5 path list. That result does not infer a process or
model benefit. Workflows, PR bodies and templates were left unchanged.

### Eligibility

Offline case preparation in [028](../028-first-return/aep.md) may proceed.
This record does not authorize a live comparison.

## Execution declaration

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Prepare one compact research input and check whether Git can supply D5 path lists.",
  "discovery": ["009 and 021 do not isolate the effect of this text.", "The D5 gate already derives added paths from Git."],
  "risk": "LOW",
  "scope": {
    "paths": ["specs/027-compact-guidance/aep.md"],
    "allowed_effects": ["Inspect pinned files and history, use private disposable copies and record a sanitized offline review here. Deliver with 028 when assigned."],
    "approval_required": ["Live workers, changed kit rules or gates, host changes, merge, publishing a release or private material"]
  },
  "steps": [
    {"paths":["specs/027-compact-guidance/aep.md"],"action":"Compare both entries and walk all five cases.","reason":"Expose any lost protection before a comparison."},
    {"paths":["specs/027-compact-guidance/aep.md"],"action":"Replay D5 path extraction on two diffs and record both outcomes.","reason":"Avoid manual transcription without losing review."}
  ],
  "verification": [
    {"command":"git rev-parse 'v1.0.3-manifest^{}'","expected":"5659a9b33cb1498acdef5f08fe1f997083e767bc"},
    {"command":"python3 ci/validate_aep.py < specs/027-compact-guidance/aep.md","expected":"PASS for one READY declaration."},
    {"command":"git diff --check","expected":"Clean diff confined to the assigned result sections."}
  ],
  "acceptance": ["Record both identities, size comparison, protection mapping and five decisions. Hold an ambiguous input.", "Report exact path coverage on both diffs and a negative control. No process or model benefit inferred."],
  "blocking_questions": [],
  "budget": {"max_repair_attempts": 2, "on_exhaustion": "Record the discrepancy and continue unaffected offline work."},
  "doc_delta": "Update this plan's offline results only."
}
```

## Related Documents

- [Default adoption](../../usage/ADOPTION_SCOPE_AND_HOSTS.md)
- [D5 documentation review](../../ci/DOC_GATES.md#gate-d5--anti-fragmentation)
- [First-return comparison](../028-first-return/aep.md)
