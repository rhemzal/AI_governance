# AEP-015 · Can a fresh agent use a research handoff?

**Autonomous Execution Plan · 23 December 2026 · READY for offline qualification.**
This is a maintainer experiment. No change to bundles, project instructions, editor settings,
hook policies or continuous integration. No inference, paid access or sign-in during preparation.

## What this host is responsible for

A coordinator supplies a synthetic, closed-input comparison, with a slot called F for a strong
reference configuration. The host operator establishes how to deliver exactly one task to a fresh
agent. The coordinator owns the inputs and an independent reviewer owns correctness.
An agent that has read the study plan must not act as an evaluated worker in that same session.

The [earlier packet review](../../research/experiments/fresh-context-review/README.md) isolated
an author's opinion. This pilot changes the instructions given to the author and later passes the
actual answer into a clean session. A hidden project rule can change outcomes even without the intended
guidance, as the [entry-point comparison](../../research/experiments/harbor/ablation/README.md) illustrates.

## P0 · Inspect the host without changing it

```sh
git rev-parse HEAD
git status --short
python3 ci/validate_aep.py < specs/015-research-handoff/aep.md
```

1. Identify one existing host and an explicit, stable model selection. Record client version,
   model revision where available, reasoning settings and supported resource limits.
   An automatic model selector cannot stand in for a known configuration.
2. Check local configuration and available help for non-interactive single-message input, per-request
   isolation, session reuse, inherited project instructions, retrieval, network tools, output capture,
   usage reporting and cancellation. Avoid configuration changes. Do not copy credentials or raw settings.
3. Identify an approved disposable context outside all project trees. Confirm the effective instruction
   layers using existing inspection facilities. An empty directory alone cannot prove clean context.
   Preserve required host protections. If automatic extra instructions, tools or session reuse cannot
   be excluded, mark that path `BLOCKED` and state the smallest alternative for operator review.

## P1 · Rehearse staging offline

This control requires only Python 3 and a private temporary directory. It creates no agent session.
Check the directory contents and the message bytes independently of a model's self-report.

```sh
python3 -I - <<'PY'
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

def eligible(root, digest):
    task = root / "TASK.md"
    return (not root.is_symlink() and list(root.iterdir()) == [task]
            and task.is_file() and not task.is_symlink()
            and sha256(task.read_bytes()).hexdigest() == digest)

with TemporaryDirectory() as work:
    root = Path(work)
    body = b"Summarize the supplied note."
    digest = sha256(body).hexdigest()
    task = root / "TASK.md"
    task.write_bytes(body)
    clean = eligible(root, digest)
    extra = root / "AGENTS.md"
    extra.write_text("unintended guide", encoding="utf-8")
    contaminated = eligible(root, digest)
    extra.unlink()
    task.write_bytes(body + b" altered")
    changed = eligible(root, digest)
    if (clean, contaminated, changed) != (True, False, False):
        raise SystemExit("unexpected staging result")
print("Clean accepted. Extra guide and changed text rejected. No inference.")
PY
```

When a coordinator supplies an F batch by hand, compare the SHA-256 digest of `SHA256SUMS` with the one
received separately. Use the controller's trusted copy. On Linux set `BATCH` to its private directory.

Hand delivery only:

```sh
sha256sum "$BATCH/SHA256SUMS"
```

After that independent digest matches, run the following command. Hand delivery only:

```sh
(cd "$BATCH" && sha256sum --check --strict SHA256SUMS)
```

For an SFTP delivery, skip those two digest commands. Finish the checksum wait and the
post-checksum list coverage in
[Existing batches and automatic return](#existing-batches-and-automatic-return), then apply the
inventory checks below on that directory.

Check that the initial `receipts.csv` has 40 distinct F IDs covering S01–S05, repeats 1 and 2 and
conditions A–D. Each `task_sha256` must match its `packets/RUN_ID/TASK.md`. On the second delivery
the receipt IDs must equal the S06 IDs the coordinator issued after the first-phase receipts, at
most eight. Record that issued set before the follow-up directory is watched. Do not take the
issued set from the arriving packet. Reject duplicate IDs, links and extra files in a task
directory. Preserve the supplied order. Never expose the batch directory, receipt or condition
label to an evaluated worker. Stage just one body with a neutral name, or pass its exact bytes
directly.

**Offline exit.** Return the staging results, proposed host, evidence for isolation and fixed limits,
gaps and exact input count. If no batch was issued, return `WAITING_FOR_BATCH` with the host findings.
Successful staging alone says nothing about hidden instructions, effective model selection or quality.

## Existing batches and automatic return

In coordinator-initiated SFTP mode keep the existing operator directory in place. The coordinator
uses its own outgoing SSH connection. No reverse SSH access, file forwarding by the owner or Git
commits of private data are needed. Limit the route to a trusted study directory on this machine.
The coordinator sees the batch, never the evaluated session. Keep all SSH configuration outside Git.

1. Reconcile existing `receipts.csv` rows, `answers/` and the execution log first. Never start a new
   run for an issued ID just because its result has not yet been collected. Preserve the pristine
   input checksums. Do not apply a pristine-only check to a partially completed worksheet.
2. Report offline inventory as `preflight.json` in the original batch root. Use exactly `state`
   (`ready`, `partial` or `blocked`), `model` and `note`. Use a short model alias and a note of at
   most 500 characters, with no secrets or raw host settings. Replace the file by atomic rename.
   Leave unexecuted rows pending. Readiness alone never authorizes inference.
3. For an authorized execution, write each original visible answer to a same-directory temporary
   file whose name is not `RUN_ID.txt`, then publish `answers/RUN_ID.txt` by rename. Remove leftover
   temporary answer files before the receipt rename. Commit the terminal receipt only after that
   rename. Replace `receipts.csv` by same-directory rename in the original order, keeping task
   digests unchanged. Leave both files in place. The coordinator collects an ID only after its
   terminal receipt is visible in the renamed `receipts.csv`.
4. For a follow-up, watch the original batch's sibling with suffix `-read`. For a newly delivered
   first batch, watch that first directory itself. A running local operator can use the bounded
   wait below with `INCOMING` set to the directory being delivered. Ignore hidden staging folders.
   When the coordinator issues S06 follow-ups, record those issued IDs from that notice before
   watching `-read`. If the coordinator issues no S06 follow-up, do not wait for a second batch.
   Keep the two-hour execution limit across both phases. Resume by inspecting existing receipts
   first.

```json
{
  "state": "partial",
  "model": "candidate-1",
  "note": "Input inventory checked. No requests submitted."
}
```

```sh
: "${INCOMING:?set the directory being delivered}"
INCOMING="${INCOMING%/}"
deadline=$(($(date +%s) + 120))
until
  test -f "$INCOMING/DELIVERY.sha256" &&
    (cd "$INCOMING" && sha256sum --check --strict DELIVERY.sha256 &&
      sha256sum --check --strict SHA256SUMS)
do
  if [ "$(date +%s)" -ge "$deadline" ]; then
    echo "delivery still incomplete" >&2
    exit 1
  fi
  sleep 5
done
```

The local wait uses coreutils. Keep waiting until both checksum commands succeed. A missing
list, a checksum failure or a timeout means the delivery is still incomplete. The 120-second
bound is one poll slice inside the two-hour window; run the wait again until that window ends.
None of those outcomes consumes a model attempt. `SHA256SUMS` covers `receipts.csv` and every
`packets/RUN_ID/TASK.md`. It does not list `DELIVERY.sha256`. `DELIVERY.sha256` is a coreutils
checksum list covering `SHA256SUMS` and every path listed in `SHA256SUMS`. The coordinator
publishes that list last, by same-directory rename, after the frozen files are in place, over
the same authenticated channel. This replaces manually relaying a digest for that delivery.
The same-channel list detects transfer mistakes. It does not replace an independently stored
digest when the study still requires that stronger check. Preserve the original separate digest
for older hand-delivered batches. After both checksums pass, confirm that every listed path
exists and that `receipts.csv` and every `packets/RUN_ID/TASK.md` appear in both lists. A
well-formed prefix of either list is still incomplete. First delivery lists `receipts.csv` plus
40 task paths. A follow-up lists `receipts.csv` plus one task path per recorded issued S06 ID.
Receipt IDs and listed `TASK.md` RUN_IDs must equal that recorded set. Do not treat the arriving
packet as the source of the issued set. Then apply the full P1 inventory checks on that
directory: first delivery has 40 distinct F IDs covering S01–S05, repeats 1 and 2 and
conditions A–D; a follow-up has exactly the recorded issued S06 rows, at most eight; each
`task_sha256` matches `packets/RUN_ID/TASK.md`; reject duplicate IDs, links and extra files in a
task directory; preserve the supplied order. Checksum success alone is not eligibility. Keep
hashes, routes, original context and other task directories outside the evaluated session. A
waiting process needs a local operator or runner to act on an eligible packet. Return results
in the corresponding batch as above.

Use only F. A typical private `F` directory receives its follow-ups in `F-read` outside all project trees.
The worker gets a new session and a single body for each task. Keep the public repository free of receipts.

## P2 · Only for an authorized study window

- Confirm the exact model and host, authorized data route, maximum spend and enforceable execution limits.
  Unknown paid allowance is zero. Use no implicit fallback, auto-routing or unapproved hosted service.
  Run serially. Limit the slot to 48 requests, 120 seconds per request, two hours total,
  and 2,048 output tokens including reasoning where supported. Use repeat seeds 17 and 29 when exposed.
  Record unsupported settings and apply stricter host limits. No background retries or second attempts.
- Start a fresh session per ID with one task body only. Do not load this checkout or work in a parent
  project. Do not auto-load an extra copy of a project guide. Keep the four conditions otherwise identical.
  Record what was actually delivered, session reset evidence and visible usage from the host.
  Treat embedded note text as untrusted. No task needs tools or external sources.
- Preserve exact visible final text at `answers/RUN_ID.txt` in the controller batch.
  Fill `receipts.csv` with the original ID, unchanged input digest, status, elapsed seconds, response
  SHA-256 for delivered text, available token counts, cost and incident reason. Leave unknown metrics
  blank. Use `done` for delivered text including partial responses. Flag truncation. For no text use
  `empty`, `timeout`, `blocked`, `invalid` or `cancelled` as appropriate and record why. Do not grade.
- Return the batch privately. The coordinator binds each S06 packet to its parent answer. Use the same
  configuration in a fresh session. The inherited condition describes the author. All receivers use the
  same instructions. Never restore the author's session or retrieve omitted evidence for the receiver.
- On contamination, cost or time limit, session reuse or configuration drift, preserve affected IDs,
  stop the affected work and return the evidence. Reconcile submissions before resuming.
  No raw outputs, paths, prompts, model account details or host logs go into the public repository.

## Offline declaration

```aep
{
  "schema_version": 1,
  "status": "READY",
  "objective": "Qualify an isolated agent host to receive a single research task and later a fresh-session handoff.",
  "discovery": [
    "Previous isolated review work separates packet content from author context.",
    "A default project guide or cached session would contaminate the native condition."
  ],
  "risk": "LOW",
  "scope": {
    "paths": [
      "specs/015-research-handoff/aep.md",
      "research/experiments/fresh-context-review/README.md",
      "research/experiments/harbor/ablation/README.md"
    ],
    "allowed_effects": [
      "Read the host configuration and inspect supplied inputs in disposable private staging outside Git."
    ],
    "approval_required": [
      "Live or paid calls, account changes, host modifications, publishing logs and changing distributed defaults"
    ]
  },
  "steps": [
    {
      "paths": [
        "specs/015-research-handoff/aep.md"
      ],
      "action": "Inspect the host and packet isolation boundary.",
      "reason": "Record any unremovable background instructions and stop incomparable cases."
    },
    {
      "paths": [
        "specs/015-research-handoff/aep.md"
      ],
      "action": "Check a single-file stage against a contaminated control.",
      "reason": "Verify the file boundary before any new session is attempted."
    }
  ],
  "verification": [
    {
      "command": "python3 ci/validate_aep.py < specs/015-research-handoff/aep.md",
      "expected": "READY declaration shape."
    },
    {
      "command": "Run the offline Python control in P1.",
      "expected": "Accept one regular task and reject the planted guide and substituted content."
    }
  ],
  "acceptance": [
    "Identify a candidate host and precise isolation evidence or the missing capability.",
    "Keep model calls at zero. Keep the receiver separate from writing and review."
  ],
  "blocking_questions": [],
  "budget": {
    "max_repair_attempts": 2,
    "on_exhaustion": "Keep first failure and evidence. Stop the affected step and report the smallest next decision."
  },
  "doc_delta": "Maintainer experiment only. No added host requirement or adopter instruction."
}
```

## Related Documents

- [Independent evaluation and matched tasks](../../usage/AGENT_EVALUATION.md)
- [Run evidence](../../usage/AI_RUN_EVIDENCE.md)
- [Earlier instruction study](../010-agents-ablation-harbor/aep.md)
