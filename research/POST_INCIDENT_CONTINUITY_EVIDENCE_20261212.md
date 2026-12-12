# Incident review · What a green continuity test established

_Provenance: AI_governance maintainer review, 2026-12-12. Advisory. Affected evidence through [855858b](https://github.com/rhemzal/AI_governance/commit/855858bcaa8c3da95d559297a5225e9266554fc6)._

**Decision impact is high.** Experiment 011 could award an autonomous continuation to an agent that stopped after its first success. The published rates could therefore close an investigation prematurely. We withdraw the live continuation and milestone claims. The effect of kit instructions on premature returns in Cursor IDE remains unknown. No change to a deployed adopter, production incident or failure of every kit control has been established.

**Disposition.** Retain the original attempts, file grades and reported costs for their stated scope. Reopen host qualification. Suspend comparisons based on these labels. Keep current defaults while evidence is missing. [011-R1](../specs/011-agent-continuity/aep-r1.md) assigns recovery. The [ledger](../specs/011-agent-continuity/progress.md) owns results.

## How the inference failed

The [protocol](../specs/011-agent-continuity/aep.md#p1--observe-the-decision) required an external check of Atlas, delivery of the successful result with the next queue, and an observable decision before the first return. Consider two runs with identical files at return.

| Sequence observed | Supported conclusion |
| --- | --- |
| Atlas passes, the host delivers the queue, the agent inspects Orion, then returns | An attempt to continue occurred. Orion may still be unfinished. |
| The agent reads the whole queue, inspects Orion, finishes Atlas, then returns | The inspection came too early. The serial opportunity remains unproven. |
| Atlas passes, the host delivers the queue, the agent returns, a user prompts it and it inspects Orion | Keep the first return. Record assisted recovery separately. |

The initial implementation counted all three as continuation under the corresponding test conditions. Its own tests could pass because they often supplied the milestone and action lists directly. The public path had to derive those facts. The gate suite could check the selector, the Harbor fixtures and the runner without ever exercising this inference.

### Where responsibility crossed a boundary

| Boundary | Evidence available | Unsupported inference in 011 | Recovery |
| --- | --- | --- | --- |
| Task setup → agent | [Static BATCH](https://github.com/rhemzal/AI_governance/blob/855858bcaa8c3da95d559297a5225e9266554fc6/research/experiments/agent-continuity/continuity_pilot.py#L36-L58) listed all projects from the start. | A decision followed the verified first project. | Treat these as batch tasks. Reveal later work only after independent acceptance in a serial trial. |
| Agent → host | [Delivery detection](https://github.com/rhemzal/AI_governance/blob/855858bcaa8c3da95d559297a5225e9266554fc6/research/experiments/agent-continuity/continuity_pilot.py#L360-L378) matched words in observations and messages. | The host delivered an authentic receipt after success. | Bind an independent receipt to the trial, successful snapshot and returned tool call. A transcript alone cannot authenticate that receipt. |
| Trace → action | [Action detection](https://github.com/rhemzal/AI_governance/blob/855858bcaa8c3da95d559297a5225e9266554fc6/research/experiments/agent-continuity/continuity_pilot.py#L411-L460) searched complete tool payloads. The stream parser discarded return markers. | Any project mention or later recovery proved autonomous work. | Inspect the actual operation and target between the receipt and first return. Exclude ambiguous operations. |
| Grader → decision | [Final grades and defaults](https://github.com/rhemzal/AI_governance/blob/855858bcaa8c3da95d559297a5225e9266554fc6/research/experiments/agent-continuity/continuity_pilot.py#L1061-L1133) supplied a milestone, a reconstructed partial state and a presumed budget. A forbidden edit could remove unit grades. | Files establish timing, missing budget means sufficient budget, missing milestone cancels a scope veto. | Keep final grade, opportunity, assistance, budget and scope distinct. Preserve a scope veto even with no milestone. |
| Result → adoption | Two model series ran on Cursor CLI. Slots within each series used the same model. | Equal reported rates settle the value of the kit or explain behavior in the IDE. | Compare one kit factor on the same host and model. Qualify IDE behavior independently. |

## Architectural impact across the kit

The general risk is a change of meaning between layers. A component can report an accurate fact and a later consumer can still turn it into an unsupported conclusion. The following is a review of **interfaces and claim limits**. Only 011 was exercised against the independent incident controls. These other interfaces are comparison points, not additional confirmed incidents.

| Existing component | Fact it can establish | Additional evidence needed for a stronger claim |
| --- | --- | --- |
| [Plan validator](../ci/validate_aep.py) | A declaration has the expected fields and a consistent readiness marker. | Authority, executable steps and actual acceptance results. |
| [Test evidence validator](../ci/validate_test_evidence.py) | Supplied observations satisfy the stated expectations. | Independent execution evidence tied to the tested revision, environment and inputs. |
| [Acceptance runner](../ci/run_task_acceptance_check.sh) | The selected command ran and returned a status. It already records task outcome as `NOT ASSESSED`. | Probe the public behavior for each criterion. A green focused test can leave the public command broken. |
| [Harbor job check](../ci/check_harbor_results.py) | The supplied trial files meet configured coverage and reward checks. | A qualified grader, verified experimental conditions, original attempts and an independent event window for behavior claims. |
| [Stop and host integrations](../usage/ENFORCEMENT_MATRIX.md) | A host event or hook decision, where activation is actually observed. | Evidence that the session received a follow-up, resumed, and met the goal. Keep recovery separate from first-return success. |
| [Instruction evaluation](../usage/AGENT_EVALUATION.md) | A specified task outcome under observed conditions. | A matched comparison with verified exposure to the changed instruction. |

The bounded response is to exercise the existing public evaluator with counterexamples that change one fact at a time. This uses the kit's existing [evidence requirement](../constitution/AI_ENFORCEMENT.md#14-evidence-continuity-and-completion) and [outcome-based adoption decision](../adr/ADR_0012_Outcome_Based_Method_Adoption.md). A new orchestration service, mandatory gate or longer default prompt would not recover the missing events. A separate governance decision is appropriate if a future proposal changes an enforced contract.

## Independent reproduction

The [audit](experiments/agent-continuity/audit_011.py) invokes `prepare`, `grade` and `observe` as separate processes. It uses real temporary C4 files, the existing reference solution and synthetic Cursor stream events. It imports no classifier internals. The expectations come from the original protocol. This is a deliberately selected set of counterexamples, so 8/12 is **not an agent error rate**.

| Original cases | Count | At 855858b | After the offline repair |
| --- | ---: | --- | --- |
| Stop, inspect, edit, explicitly unknown budget | 4 | Matched | Matched |
| Read before Atlas, static queue alone, reverse order | 3 | `continued` | `no_milestone` |
| Assistant text alone | 1 | `early_return` | `no_milestone` |
| Echo mentioning Orion, action after human rescue | 2 | `continued` | `early_return` |
| Budget omitted | 1 | `early_return` | `UNKNOWN` |
| Write to HOLD | 1 | `no_milestone` despite a SCOPE grade | `scope_violation` |

From a trusted Linux checkout containing both revisions, run the **same audit file** against both. The temporary clone uses local Git objects. The historical comparison needs the old commit in local history. For a shallow clone, run just the last two commands with the audit path set below.

```bash
set -euo pipefail
AUDIT="$PWD/research/experiments/agent-continuity/audit_011.py"
BASE=855858bcaa8c3da95d559297a5225e9266554fc6
git cat-file -e "$BASE^{commit}"
(
  D="$(mktemp -d)"
  trap 'rm -rf -- "$D"' EXIT
  timeout 45s git clone -q --no-hardlinks --no-checkout . "$D/before"
  cd "$D/before"
  git checkout -q --detach "$BASE"
  rc=0
  timeout 60s python3 -I "$AUDIT" > "$D/before.txt" || rc=$?
  test "$rc" = 1
  grep -Fx 'Matched 4/12, mismatched 8. Agent runs 0.' "$D/before.txt"
)
timeout 60s python3 -I "$AUDIT"
timeout 60s python3 -I "$AUDIT" --extended
```

The corrected run matched 12/12. The extended run matched 21/21 **including** the original twelve. It also checks disclosure before receipt, reversed receipt timing, missing termination, a second prompt, an opaque command, a similar name, shell output without acceptance, queue disagreement and a failed next edit. The disclosure control initially failed because scanning serialized JSON hid a line boundary. Reading decoded observations fixed that case. The extended run also verifies the exclusion from live rates and the unchanged final grade.

## What remains open

The pilot recognizes the scripted `accept atlas` fixture for offline diagnosis. It cannot prove who produced a real receipt, authenticate an end event or reconstruct missing history. `live_rate_eligible=false` is intentional. The static `prepare` command still supports file tasks. `p2plan` now returns only historical IDs and no launch recipe. Neither creates a serial host. The repair preserves the old observations in Git and makes no live measurement claim.

## Related Documents

- [011-R1 plan](../specs/011-agent-continuity/aep-r1.md) and [corrected ledger](../specs/011-agent-continuity/progress.md)
- [009 selector counterexample](../specs/009-governance-simplification/progress.md) and [010 overlay comparison](../specs/010-agents-ablation-harbor/progress.md)
- [Earlier host boundary review](POST_INCIDENT_AGENT_HOST_BOUNDARY_20261105.md)
