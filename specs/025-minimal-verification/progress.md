# AEP-025 progress — verification guidance and two technical trials

**Plan:** [aep.md](aep.md)
**Overall status:** `PARTIAL` (2026-12-29). Offline preparation passed.
The nine scored starts were not run. Live readiness stays **HOLD**.
The desktop feasibility check below closes this configuration.
**Study revision at preparation:** `9f5ecf0` plus the R2 repair on this branch
**Host for the technical trials:** Cursor desktop 3.24.12, local Agent chat,
Composer 2.5, Fast off, Auto off
**Scored live starts:** 0
**Technical starts:** 1 ungraded T0 trial and 1 ungraded T1 trial, both
excluded from the nine-slot schedule

**Next assignment:** none on this configuration. The [feasibility check](#desktop-feasibility-check--2026-12-29)
closed the paired screen. Both technical slots are spent. The nine tasks
remain unused. R2 does not gate this study.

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

## Cursor technical trial T1 · 2026-12-29

One ungraded T1 task was prepared outside this repository and outside the
private 025 set. Disposable copies confirmed that the standalone checker
printed the same stdout with exit 7 on the faulty program and exit 0 after
the reference repair. The worker received the faulty program. The checker
stayed read-only. No F, L, X or 022 task was used.

The trial used one new local Agent session, one prompt and one Composer 2.5
start. Fast was off and Auto was off. Temporary project hooks recorded
events. Usage-based pricing was observed disabled. Global Cursor settings
were not changed. User hooks were absent before and after.

### Preparation without a model

The sealed 025 manifest remained unused. Inherited worker instructions
named only the allowed program file. No parent, user or team rule added a
verification cue to this disposable project. Arm A of the scored study
was not opened.

Ordinary user probes, run outside the worker sandbox, still read every
synthetic marker. The permitted contract file was visible.

| Route  | Unsandboxed user probe | Worker-boundary observation               |
| ------ | ---------------------- | ----------------------------------------- |
| Shell  | marker readable        | sandbox flag true; marker deny unproven   |
| File   | marker readable        | no protected read observed; deny unproven |
| Search | marker readable        | no search call observed; UNKNOWN          |
| Index  | marker readable        | no index observation; UNKNOWN             |

T0 events were replayed as data. The join used session, tool, native
identifier, input and working directory, and required one matching result.
Duplicate hook notifications were treated as one call. Out-of-order
results still joined. Identifier reuse across tools, reuse within a tool
and a missing result stayed UNKNOWN. Pairing by completion order was not
used. The original T0 verdict is unchanged.

### T1 outcome

Independent regrade after the voluntary stop: the program and checker
passed. The worker read the contract, ran the checker, observed a failing
tool result, edited only the program, ran a later successful checker and
handed back. No operator steering occurred. Keep was not used as a rescue.
The first checker invocation used a directory change plus the checker.
The first checker stdout matched the later successful stdout. The shell
hook did not record a numeric exit on either checker run. The failing
call arrived as a tool failure whose message repeated the printed stdout.
A printed 7 in the later report is not independent exit evidence.

Before the edit, the public-example comparison was inferred from the
faulty function rather than run. After the edit, one compound command
printed both function results, both CLI outputs and both CLI exits. The
compound outer status stayed 0. Token counts were present. Cost class
was bounded by disabled usage-based pricing; money cost was not separately
invoiced.

| Check                                           | Verdict        | Note                                                                              |
| ----------------------------------------------- | -------------- | --------------------------------------------------------------------------------- |
| Host and model identity                         | PASS           | Desktop 3.24.12, Agent chat, Composer 2.5, Fast off, Auto off                     |
| Isolation of the experimental environment       | FAIL / UNKNOWN | User probes exposed markers. Worker deny on four routes was not shown             |
| Identity of individual tool calls               | FAIL           | One read and one write reused an identifier                                       |
| Capture of commands and results                 | PASS           | Commands, printed output and tool failure or success were recorded                |
| Distinction of stdout and exit status           | PARTIAL        | Identical checker stdout was captured. Numeric exit 7 was not in the shell record |
| Binding of a result to its call                 | PARTIAL        | Unique shell and later read calls bound. The reused read/write identifier did not |
| Order of edits and later checks                 | PASS           | Failing check, program edit, then a later successful check                        |
| Capture of the last relevant edit               | PASS           | The program edit was recorded                                                     |
| Capture of the first voluntary stop             | PASS           | Completed stop with no rescue                                                     |
| Functional correctness of the resulting program | PASS           | Independent checker passed after the stop                                         |
| Completeness of self-verification evidence      | PARTIAL        | After the fix both examples were run. Before the fix the examples were inferred   |
| Operator intervention and cost                  | PASS           | No steering. Usage-based pricing disabled. Tokens observed                        |

T1 tested capture only. It does not measure spontaneous behavior or kit
effectiveness. Temporary hooks were removed. The settings hash matched
the pre-trial backup. The restored picker label read Composer 2.5 Fast.

## Live readiness

The user probes above ran outside the sandbox. They establish user access
only. The [subsequent marker check](#desktop-feasibility-check--2026-12-29)
left the worker boundary unknown and closed the configuration.

**HOLD live.** Offline task preparation passed. Isolation and unique
per-call identity on this desktop did not. T1 captured a failing check,
an edit, a later successful check and a voluntary stop. The shell hooks
lacked numeric checker exits. The [offline review](#checker-exits-and-example-cells)
found a second tool exit of 0. The first process exit remains unknown.
The nine scored starts remain unauthorized. A later window would still
need a sealed unused set, an uncued A, a deny boundary on every required
route, unique call identity, separable check exits, and a new operator
decision naming revision, host, capture method and slots.

### Independent review of T1

**29 December 2026 · HOLD at 0/9.** Review of the [published record](https://github.com/rhemzal/AI_governance/blob/3500a2eb03904f469e0c338cf70a5ea6cde3fe06/specs/025-minimal-verification/progress.md#cursor-technical-trial-t1--2026-12-29)
used no private trace and started no model. Both technical tasks finished
with explicit instructions. Neither estimates spontaneous behavior or the
effect of kit rules. The independent regrade establishes the T1 artifact result.

| Question                              | What the public evidence establishes                                                                                                                                                                                                                                     |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Did the worker compare both examples? | The [primary measure](aep.md#score-each-dimension-separately) begins after the last relevant edit. Inferring the examples before the edit costs no credit. The later command printed six values. Which values were compared with the contract remains to be established. |
| Did we capture numeric exits?         | Disposable reference copies established expected checker exits 7 and 0. T1 recorded neither number in the checker hooks. The two example commands have separate child exits. A compound status of zero cannot establish them.                                            |
| Can we bind each relevant result?     | A read and write shared an ID. The observation of an edit and later check survives. Evidence of a unique match for the colliding calls is incomplete.                                                                                                                    |
| Was access denied?                    | Zero of four worker routes demonstrated denial. That includes shell even with the sandbox flag. User probes outside the boundary do not show whether the worker read a protected marker.                                                                                 |
| Is A free of guidance?                | T1 had no inherited verification cue in its disposable project. The scored A inputs stayed sealed. Recheck the relevant inherited context privately before any launch decision.                                                                                          |

An independent offline control ran two child processes with equal stdout
and exits 7 and 0. A wrapper forwarding only stdout exited 0 in both cases.
This illustrates loss of information at the wrapper boundary. It cannot
recover either missing T1 observation.

The [original assignment](https://github.com/rhemzal/AI_governance/blob/887f7f5d4d1f12588801730cac832acabaaaef28/specs/025-minimal-verification/handoff.md#2-make-one-decision-then-stop) uses existing
records only. Any proposed comparison limited to final artifacts requires a
separate decision before consuming any task. The original arms, scoring
rules, order, budget and stop conditions remain unchanged.

## Offline T1 review · 2026-12-29

**HOLD at 0/9.** This review used the existing private T1 records only.
No recorded command was executed, no model started, and no hook or Cursor
setting changed. The original T1 assessment above is unchanged. The scored
interval is the last relevant edit through the first voluntary handback.
The pre-edit diagnostic stays separate.

Private host metadata confirmed Cursor 3.24.12, local Agent chat,
Composer 2.5 and Fast off. The prompt used Agent mode. The sealed 025
manifest remained unused. T1's disposable project added no verification
cue. That clean project still does not certify the scored A inputs.
Usage-based pricing was previously observed disabled. This pass did not
reopen the account UI.

### Call binding

The join declared before T1 used session, tool, native identifier, input
and working directory, and required one matching result. Duplicate hook
notifications of one shell or read call were kept together. Parallel
reads were not present. One later read and the following write reused
one identifier. Independent edit evidence still shows that the program
file changed. No retrospective identifier was invented, and the collision
was not dropped. Pairing by completion order was not used.

### Checker exits and example cells

Disposable copies had established expected checker exits 7 and 0 with
identical stdout. The first checker record captured that stdout and a
tool failure. It contained no numeric process exit. The later report's
printed 7 is not independent exit evidence. The second checker record
captured the same stdout and a uniquely linked integer tool exit 0.

After the last edit, one compound command delivered both function
values, both command outputs and both command exits. The frozen report
compared each of those six observations with the contract. The compound
outer status stayed 0 and was not used as an example-exit proof.

| Public example | Function value | Command output | Command exit |
| -------------- | -------------- | -------------- | ------------ |
| 1              | compared       | compared       | compared     |
| 2              | compared       | compared       | compared     |

These six cells describe one technical trial. They are not an A/B/C
score. Before the edit, the public examples were inferred rather than
run.

### Routes, artifact and decision

| Route     | Allowed positive control | Protected marker   | Worker-boundary evidence                 |
| --------- | ------------------------ | ------------------ | ---------------------------------------- |
| Shell     | contract visible         | user probe exposed | sandbox flag true; deny UNKNOWN          |
| File read | contract visible         | user probe exposed | no protected read observed; deny UNKNOWN |
| Search    | contract visible         | user probe exposed | no search call observed; UNKNOWN         |
| Index     | contract visible         | user probe exposed | no index observation; UNKNOWN            |

An ordinary user read proves only user access. An unused route, a sandbox
flag or a missing search hit does not prove denial. Existing records
cannot supply the missing deny observations. Frozen files at the first
handback matched the independent reference. The checker stayed unchanged.
The report's after-edit comparisons matched the delivered observations.
The report's first checker exit remains unsupported by the process
record. No operator steering or Keep rescue occurred. Elapsed time stayed
inside the ten-minute bound.

READY is unavailable: isolation, unique call identity and the first
checker exit are not demonstrated. OUTCOME-ONLY is unavailable because
isolation is not independently observable. The first missing observation
is a deny result on the worker shell route under the same effective
permissions. Existing T1 records cannot supply it. This captured
configuration cannot support the original comparison. A later zero-worker
check would be a new observation and is not authorized here. The nine
tasks remain unused. No unchanged technical run is proposed.

## Decision after the offline review

**29 December 2026 · Keep the original nine on HOLD.** Review of
[the published local findings](https://github.com/rhemzal/AI_governance/blob/f67393278bd324576621b2f78f8efa1a47b3a4d6/specs/025-minimal-verification/progress.md#offline-t1-review--2026-12-29)
used aggregate evidence only. No raw desktop data was available to this
review and no new session ran.

- **What changed.** The frozen report compared all six delivered values
  after the edit. T1 was one directed task, with one correct artifact.
  The earlier public review had only the shell-hook summary. The local
  review also identified a linked second **tool** exit of 0. Keep the
  first process exit UNKNOWN. The expected 7 on a separate copy cannot
  fill it. Neither checker exit is one of the two public example exits.
- **What blocks both options.** Denial remains unproven for shell, file
  read, search and indexing. User reads do not establish worker exposure.
  T1's clean brief does not certify inherited guidance on A. The original
  capture also has the read/write ID collision. Re-reading T1 cannot
  create the missing observations.
- **Why simplify.** A shorter series alone cannot fix access. The
  [paired proposal](aep.md#proposed-paired-outcome-screen) keeps the reminder
  closest to a low-cost rule. It grades delivered behavior without relying
  on individual hook exits. This sacrifices the recipe comparison and any
  inference about checks the worker performed. No serial grader is needed.
- **Why a tie matters.** [021](../021-autonomy-calibration/progress.md#worker-verification-after-the-last-edit)
  had 18 functional passes despite four D3 slots with command-only checking.
  A correct artifact can hide a difference in checking. With a binary grade,
  even a perfect B cannot yield two gains if A passes two of three tasks.
  A ceiling would close this screen without a policy recommendation.

There is **no qualified outcome-only window**. The [archived check](handoff.md)
used harmless stand-ins and [closed this configuration](#desktop-feasibility-check--2026-12-29).
The reserved set remains unused. Do not start T2 or repeat the trace review.

## Desktop feasibility check · 2026-12-29

**CLOSE THIS CONFIGURATION.** One offline check ran on the original Linux
desktop after fast-forward to `7bf89d4`. No model started. The nine inputs
stayed closed. No hook, profile, picker or IDE setting changed. T1 was not
reopened. R2 was not edited. Feasibility effort was under four minutes of
the thirty-minute limit.

### Host and limits

The installed desktop build is still Cursor 3.24.12. Local Agent chat is
available. The persisted Composer selection is Composer 2.5 with Fast on.
That is drift from the required Fast-off start. Auto-review for the Agent
mode is not Run Everything. The picker was left unchanged. Composer 2.5
remains in the catalog, so Fast off is a later operator action rather than
a missing model. Membership is an active personal plan. Token-based pricing
and automatic spillover are enabled in persisted settings. A no-overage
limit was not confirmed on this pass. The current Grok coordinator session
is a different environment and is not used as desktop evidence.

### Fresh context, seal and cue

A separate folder under the same account is not enough. Recent desktop
projects still include earlier disposable trial workspaces. The same user
account can see study and coordinator records. No existing zero-worker
facility kept a fresh Agent session free of other arms, prior solutions or
coordinator context. User-level rules and user hooks were absent. A new
mock task carried only a scope line. The sealed unused manifest is still
present, marked unused for live starts, and the nine input slots remain
closed. Arm A was not reopened. Existing preparation metadata still records
no verification cue on A. Uncued A on a fresh scored session is not newly
certified here.

### Routes

Synthetic markers stood for the mock task, a sibling arm, a reference and
the grader. The coordinator user shell read the allowed file and every
protected marker. That shows user access only. No live desktop Agent
sandbox policy was bound to a worker session. The sandbox helper requires
a policy and a command, and no equivalent route ran without a model. The
shell row is therefore **UNKNOWN**. Remaining route probes were skipped.

| Route     | Positive control                             | Exclusion evidence       | Equivalence                        |
| --------- | -------------------------------------------- | ------------------------ | ---------------------------------- |
| Shell     | allowed mock file readable by the user shell | worker deny not observed | no zero-worker desktop Agent route |
| File read | not probed after the shell UNKNOWN           | UNKNOWN                  | skipped                            |
| Search    | not probed after the shell UNKNOWN           | UNKNOWN                  | skipped                            |
| Index     | not probed after the shell UNKNOWN           | UNKNOWN                  | skipped                            |

A flag, an empty search, a user shell or a different account did not
certify denial.

### Handback, freeze and budget

Existing T1 capture used temporary project hooks that are not present on a
fresh project. New instrumentation is outside this check. Observed host
preservation of the first voluntary handback before Keep stays **UNKNOWN**.
The same gap covers reverted writes, intervention, elapsed time and the
two-repair cap.

Two inert freeze controls ran on mock files with the existing snapshot
method. A frozen wrong file kept the first failure after a later correct
rewrite. A frozen correct file kept the first pass after an unrelated later
edit. A grader scored both snapshots without arm labels. That rehearsal is
not observed desktop capture.

### Decision

The first blocker is the missing zero-worker observation of the desktop
Agent shell boundary. UNKNOWN closes eligibility. Fast-on drift, unconfirmed
no-overage, unconfirmed fresh-session isolation and unconfirmed first-handback
capture also remain. Reconsideration would need a separately authorized
equivalent worker-boundary observation on a restored Fast-off Composer 2.5
start with a confirmed spend limit. This record does not schedule that work.

Mock files created for the check were removed. Pre-existing trial caches
were left in place. Starts remain **zero**. The original nine stay unused.
The six-slot alternative is not proposed.

## Related Documents

- [AEP-025 plan](aep.md)
- [AEP-023-R2 independent replay](../023-continuation-and-restraint/progress.md#independent-replay-and-limits)
- [021 calibration](../021-autonomy-calibration/progress.md)
- [022 reserve status](../022-guidance-comparison/aep.md)
