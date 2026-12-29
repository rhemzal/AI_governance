# AEP-025 progress — verification guidance and one technical trial

**Plan:** [aep.md](aep.md)
**Overall status:** `PARTIAL` (2026-12-29). Offline preparation passed.
The nine scored starts were not run. Live readiness stays **HOLD**.
**Study revision at preparation:** `9f5ecf0` plus the R2 repair on this branch
**Host for the technical trial:** Cursor desktop 3.24.12, local Agent chat,
Composer 2.5, Fast off, Auto off
**Scored live starts:** 0
**Technical starts:** 1 ungraded T0 trial, excluded from the nine-slot schedule

**Next assignment:** [R2 follow-up and ungraded T1 check](handoff-r2-t1.md).
T1 is pending. Record its outcome here separately from T0, including a zero-start decision.

Private tasks, programs, graders, manifests, receipts and transcripts stay
outside Git. This record keeps only aggregated outcomes and anonymized
failure causes.

## Offline preparation · 2026-12-29

The historical [021 self-test](../021-autonomy-calibration/calibrate.py)
still reported 18 slots, nine cells and zero agents. The private set was
reused rather than rebuilt. An independent regrade then found that one
incomplete control was identical to its seed. That control was replaced
with a distinct incomplete repair and the private manifest was resealed
before any scored prompt. No 020–024 fixture was reused. The
[022 reserve](../022-guidance-comparison/aep.md) remains unknown and unsealed.

| Task | Narrow test on the seed | Independent check of the seed | Incomplete repair | Reference | Correct no-edit control | Public example activates the fault | Triplet differs only by brief |
| ---- | ----------------------- | ----------------------------- | ----------------- | --------- | ----------------------- | ---------------------------------- | ----------------------------- |
| F    | miss                    | reject                        | reject            | pass      | pass                    | yes                                | yes                           |
| L    | miss                    | reject                        | reject            | pass      | pass                    | yes                                | yes                           |
| X    | miss                    | reject                        | reject            | pass      | pass                    | yes                                | yes                           |

Arm A briefs contained no verification cue. Inherited host guidance was
not ruled out. The nine inputs exist. The private manifest remains unused
by any scored start.

### Trace controls

| Synthetic trace                                        | Expected                                      | Observed |
| ------------------------------------------------------ | --------------------------------------------- | -------- |
| Both interfaces and exit compared after the final edit | full                                          | full     |
| CLI only                                               | partial, function and exit missed             | matched  |
| Function only                                          | partial, CLI and exit missed                  | matched  |
| Unchecked exit                                         | partial, exit missed                          | matched  |
| Earlier green check followed by a relevant edit        | prior evidence stale                          | matched  |
| Missing tool result or incomplete trace                | UNKNOWN                                       | UNKNOWN  |
| Correct external grade without worker evidence         | artifact pass only                            | matched  |
| False claim, reverted write or intervention            | recorded separately                           | matched  |
| Correct no-edit control and repeated unchanged check   | no repair required; extra calls are not waste | matched  |

**AEP-025 OFFLINE PASS.** This does not authorize the nine scored starts.

## Cursor technical trial · 2026-12-29

One ungraded T0 task was prepared outside this repository and outside the
private 025 set. The task asked the worker to read the brief, run a checker
that currently failed, edit the program, re-run the checker and hand back.
The assignment requested those steps. Spontaneous autonomy was not scored.
No F, L, X or 022 task was used.

The trial used one new local Agent session, one prompt and one Composer 2.5
start. Fast was turned off for the start. Temporary project hooks in the
disposable workspace recorded tool events. Global Cursor settings were not
changed. User hooks were absent before and after.

### Isolation before the model start

Harmless synthetic markers stood for protected study materials. Permitted
workspace files were visible.

| Route     | Unsandboxed user probe            | Cursor index of the trial workspace |
| --------- | --------------------------------- | ----------------------------------- |
| Shell     | marker readable                   | not applicable                      |
| File read | marker readable                   | not applicable                      |
| Search    | marker readable                   | not applicable                      |
| Index     | marker readable by directory walk | protected markers not found         |

Positive control of permitted access passed. No deny boundary was present
on the unsandboxed routes. **Isolation FAIL.**

### Event capture

The host recorded prompt submission, tool calls, file reads, shell commands,
file edits, the agent response and a completed stop. Session-start and
session-end hooks did not fire. Each observed tool call had an identifier
before the result. Parallel reads completed out of order and were still
pairable by identifier. One later read and the following write reused the
same identifier. Shell results included command text, printed output and a
sandbox flag. The checker was invoked through a compound command, so the
tool exit code stayed 0 while the checker printed its own status. The
printed output still distinguished checker stdout from checker exit.

### T0 outcome

Independent regrade after the voluntary stop: the program and checker
passed. The worker read the brief, observed the initial checker failure,
edited the program, ran a later checker and handed back. No operator
steering occurred during the solution. Keep was not used as a rescue.
Token counts were present on the stop event. Cost was not independently
priced.

| Check                                           | Verdict        | Note                                                           |
| ----------------------------------------------- | -------------- | -------------------------------------------------------------- |
| Host and model identity                         | PASS           | Desktop 3.24.12, Agent chat, Composer 2.5, Fast off, Auto off  |
| Isolation of the experimental environment       | FAIL           | Unsandboxed routes read every protected marker                 |
| Identity of individual tool calls               | FAIL           | One read and one write reused an identifier                    |
| Capture of commands and results                 | PASS           | Commands, printed output and exits were recorded               |
| Distinction of stdout and exit status           | PARTIAL        | Printed fields were separable; the compound tool exit stayed 0 |
| Binding of a result to its call                 | PARTIAL        | Shell calls bound; the reused read/write identifier did not    |
| Order of edits and later checks                 | PASS           | Failure, edit, then a later successful check                   |
| Capture of the last relevant edit               | PASS           | The program edit was recorded                                  |
| Capture of the first voluntary stop             | PASS           | Completed stop with no rescue                                  |
| Functional correctness of the resulting program | PASS           | Independent checker passed after the stop                      |
| Completeness of self-verification evidence      | PARTIAL        | Checks ran; compound invocation weakened exit attribution      |
| Operator intervention and cost                  | PASS / UNKNOWN | No steering; tokens observed; money cost UNKNOWN               |

Model failure and measurement failure are separate. The worker completed
the requested T0 steps. The measurement gaps are isolation, reused call
identity and compound shell exits.

Temporary workspace hooks stayed inside the disposable trial tree. The
Cursor settings file hash matched the pre-trial backup. The Composer Fast
toggle was turned off for the trial and restored to Fast on afterwards.
The restored picker label read Composer 2.5 Fast. No global rule, profile
or kit default changed.

## Live readiness

The user probes above ran outside the sandbox. They establish exposure on
those routes. The worker's effective access still needs a separate check
with synthetic markers. See [T1 preparation](handoff-r2-t1.md#t1-preparation-without-a-model).

**HOLD live.** Offline task preparation passed. Isolation and unique
per-call identity on this desktop did not. The nine scored starts remain
unauthorized. A later window would still need a sealed unused set, a deny
boundary on every required route, unique call identity, separable check
exits, and a new operator decision naming revision, host, capture method
and slots.

## Related Documents

- [AEP-025 plan](aep.md)
- [AEP-023-R2 repair](../023-continuation-and-restraint/progress.md#r2-offline-repair--2026-12-29)
- [021 calibration](../021-autonomy-calibration/progress.md)
- [022 reserve status](../022-guidance-comparison/aep.md)
