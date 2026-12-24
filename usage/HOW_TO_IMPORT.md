# How to Import This Kit Into Another Repo

_Provenance note: Imported copies should preserve origin information. This kit includes a short “Provenance” banner at the top of import-target documents; keep it to retain traceability._

This kit is documentation-first governance: you import it to make AI-assisted changes enforceable (rules, gates, ADR discipline, and auditability).

## Import Bundles (Machine-Readable)

Do not import everything by default. Use `kit-manifest.yml` at the kit root to select a bundle:

| Bundle         | When to use                                                                                                                                    |
| -------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| `minimal`      | Fastest useful adoption: agent projections, core rules, daily enforcement, quick recipes, ADR template.                                        |
| `standard`     | Recommended baseline: `minimal` plus `constitution/`, `ci/`, `adr/`, `usage/` and the overlay template, subject to exclusions.                 |
| `architecture` | Architecture selection and advisory RAG notes (decision framework, style matrix, taxonomy, data modeling, terminology, `architecture/rag/`).   |
| `research`     | Advisory research and external playbook references (`research/`).                                                                              |
| `full`         | Complete copy import (Option A below): composes `standard` + `architecture` + `research`, plus `interface/`, `notes/`, and full `governance/`. |

Bundle paths use `extends` / `composes` resolution (union, deduplicated). Importers must honor `exclude` entries (e.g. `notes/local/**`).

For humans: start with `minimal` or `standard`, then add bundles as needed.
For agents and automation: read `kit-manifest.yml` first; use `usage/ADOPTION_BUNDLES.md` for human-oriented bundle selection.

## Choose an Import Strategy (When to Use What)

Pick based on two questions:

1. Do you want **upstream updates**?
2. Will you **customize** the governance baseline?

### Quick Decision Guide

- Choose **Copy** if you want a stable snapshot and fast adoption (most teams).
- Choose **Git Submodule** if you want upstream updates with explicit version pinning.
- Choose **Fork** if you will materially change rules/gates and want to own the baseline.

### Signs You Should Prefer Each Option

**Prefer Copy when**:

- You need the fastest path to “working governance” (days, not weeks).
- You want a stable baseline and you do not plan frequent governance changes.
- Your organization restricts submodules or has tooling friction around them.

**Prefer Git Submodule when**:

- You want upstream improvements over time.
- You can handle occasional merge/rebase effort for docs.
- You can enforce a pinned commit SHA (avoid "floating" governance).

**Prefer Fork when**:

- You will rewrite or extend the constitution/gates materially (org-specific policy).
- You need language/jurisdiction-specific compliance wording.
- You want to keep your governance changes private or controlled.

## Core Principle (Regardless of Option)

Avoid duplication: have one canonical source for each rule/gate.
When you must add local rules, add them as **project-specific overlays** and clearly state precedence.

See:

- `usage/LOCAL_OVERLAY_AND_PRECEDENCE.md`

This kit provides a ready-to-copy overlay template:

- `governance/LOCAL_OVERLAY_TEMPLATE.md` (copy to `governance/LOCAL_OVERLAY.md` in the target repo and customize)

## If You Already Have Governance

Decide which of these this kit will be in your repo:

- **Upstream baseline**: this kit is the canonical source for rules/gates; your repo adds a local overlay.
- **Reference only**: this kit is informational; your existing governance remains canonical.

Do not run with two sources of truth.

Recommended: record the decision as an ADR using `adr/ADR_TEMPLATE.md` (title suggestion: “Governance Baseline: Imported Kit vs Local”).

If you want an AI to assess what to adopt (and in what order), see:

- `usage/FOR_EXISTING_PROJECTS.md` (host vs kit paths, agent context, maintainer sequence)
- `usage/QUICKGUIDE.md` (Recipe D/E: adoption assessment prompts)

## Governance Versioning (Recommended)

To keep governance auditable over time, record which kit version you imported.

See `VERSIONING.md` for version series (`0.x` vs `1.0+`) and changelog label meanings (`Governance-impacting`, `Advisory-only`, `Import bundle change`, `Breaking rule change`).

**If you Copy**:

- Record the import as an ADR (what was imported, date, and source commit/tag if known).
  - Do not remove the “Provenance” banner from imported documents.

**If you use a Submodule**:

- Pin to a commit SHA.
- Treat updates as dependency upgrades and record upgrades as an ADR (old SHA → new SHA, why, what enforcement changed).
- Do not remove the “Provenance” banner from documents.

**If you Fork**:

- Maintain your own version tags.
- Keep a policy for upstream cherry-picks (optional but recommended).
- If you relicense or materially rewrite the kit, update the provenance banner accordingly.

## Kit root, project root, and file ownership

The **kit root** holds the imported snapshot, normally `vendor/AI_governance/`. All manifest paths and references to kit documents are relative to that root. The **project root** owns application code, test commands, task paths, project ADRs, the active `governance/LOCAL_OVERLAY.md`, and agent/workflow entry points. Do not run the kit's maintainer commands as if they were the project's test suite.

| Material                                                               | Destination / action                                                                                                        |
| ---------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| Selected kit files, including its agent projections and root meta docs | Fresh kit root, preserving paths inside that root                                                                           |
| Host `AGENTS.md` and `.github/copilot-instructions.md`                 | Preserve existing content; merge a short entry point after resolving policy conflicts                                       |
| Host `CHANGELOG.md`, `DEVELOPMENT.md`, `VERSIONING.md`                 | Remain project-owned; kit copies stay below the kit root                                                                    |
| Active overlay and project adoption/architecture ADRs                  | Project-owned paths outside the imported snapshot                                                                           |
| PR template and workflow YAML                                          | Upstream-only setup inputs from the **same pinned revision**; merge/adapt into host-owned files only when adopting the gate |

A full manifest catalog is included in every baseline. Record the actual selected bundles separately in the host entry point/overlay; catalog membership does not mean an optional bundle was imported. Minimal includes the architecture framework and glossary required by the constitution; the remaining architecture corpus and trigger map are optional upstream/add-on context.

## IDE host adapters

The kit snapshot and governance policy are shared; instruction and skill discovery is
IDE-specific. Merge a short pointer into each IDE used on the project, without copying
divergent policy text:

| IDE / harness            | Native project instruction route                                   | Tier B skill route                                |
| ------------------------ | ------------------------------------------------------------------ | ------------------------------------------------- |
| Cursor                   | Existing `AGENTS.md`; optional `.cursor/rules/`                    | `.cursor/skills/governed-work/SKILL.md`           |
| VS Code + GitHub Copilot | Existing `AGENTS.md` plus merged `.github/copilot-instructions.md` | `.github/skills/governed-work/SKILL.md`           |
| Other IDE / harness      | Its documented project instruction file                            | Its documented workspace skill path, if supported |

For each selected IDE, verify discovery and routing in a fresh session with one bounded
task. A file existing on disk is not activation evidence. Record tested IDE/harness,
version, entry path, task, and observed result. A project opened in multiple IDEs still
has one policy source; do not let agents write to the same checkout concurrently.
The upstream path-only regression
[`test_opt_in_copy_smoke_checks_skill_entry_and_pin_only`](../ci/gate_tests/test_work_procedures.py)
checks copied files, not IDE discovery or routing.
Tier C provides separate native Stop adapters for Cursor and VS Code + GitHub Copilot.
VS Code agent hooks are Preview. A configured adapter and its contract tests do not prove
host dispatch; verify it in a fresh session in the matching IDE as described in
[`OPT_IN_STACK.md`](../governance/experimental/spec_gates/OPT_IN_STACK.md).

## Option A: Copy into a fresh kit directory

Choose `minimal` or `standard`, with declared optional add-ons. Use `full` only with the justification in `usage/ADOPTION_BUNDLES.md`. Resolve recursive `extends` / `composes`, union/deduplicate paths, and honor `exclude`. Never recursively copy the kit over the project root or an existing kit directory. If `vendor/AI_governance` already exists, do not delete it to make the command below succeed. Use the re-adoption command instead.

The reference tool `ci/import_bundle.py` is in the **pinned upstream checkout** (and standard/full imports). It requires Python 3.9+ and Git; convert the manifest with yq v4.44.3. Minimal imports remain documentation-only: running the upstream import tool does not add Python scripts to the imported bundle.

Before copying:

1. Obtain a reviewed, clean kit checkout at a specific commit; do not rely on a floating branch or an unverified advertised tag.
2. Identify the project root, selected bundles and unused destination. Inspect existing host agent instructions, overlay, workflow/PR template, ADRs and root meta files. List conflicts and the intended manual integration; copying does not authorize overriding them.
3. Use exclusive ownership of the target directory during the copy. The helper refuses existing targets, symlinks, traversal paths and non-regular selected Git entries. It is not a sandbox against a concurrent process changing filesystem paths.

Set `KIT_SOURCE`, `KIT_REVISION` (full commit SHA), and `PROJECT_ROOT` to the reviewed checkout/revision and existing target project directory. Run from a shell with yq v4.44.3 available:

```bash
set -euo pipefail
: "${KIT_SOURCE:?Set the pinned upstream checkout path}"
: "${KIT_REVISION:?Set its reviewed full commit SHA}"
: "${PROJECT_ROOT:?Set the existing target project directory}"
test -d "$PROJECT_ROOT"
test "$(git -C "$KIT_SOURCE" rev-parse HEAD)" = "$KIT_REVISION"
git -C "$KIT_SOURCE" diff --exit-code HEAD --
KIT_IMPORT_JSON=$(mktemp)
trap 'rm -f "$KIT_IMPORT_JSON"' EXIT
yq -o=json '.' "$KIT_SOURCE/kit-manifest.yml" > "$KIT_IMPORT_JSON"
python3 "$KIT_SOURCE/ci/import_bundle.py" \
  --manifest-json "$KIT_IMPORT_JSON" --source "$KIT_SOURCE" \
  --destination "$PROJECT_ROOT/vendor/AI_governance" --bundle standard
python3 "$KIT_SOURCE/ci/import_bundle.py" \
  --manifest-json "$KIT_IMPORT_JSON" --source "$KIT_SOURCE" \
  --destination "$PROJECT_ROOT/vendor/AI_governance" --bundle standard --check
```

Use the same selection for copy and check. Change `--bundle standard` to `--bundle minimal` for the small baseline, or append `--bundle architecture` / `--bundle research` as declared. `--bundle full` is used alone. The helper reads **Git-tracked working-tree files** from the source; the clean-revision check above binds them to the recorded SHA. Untracked files are never imported. The JSON input must be converted from that checkout's manifest; the helper does not fetch or infer an upstream revision.

In manifest copies, `--check` also rejects leftover maintainer ledgers, the
maintainer denylist and captured Cursor host runs. It leaves local exclusions
such as `notes/local/` alone. Compare a staged upgrade with the pinned source
only when you expect a pristine copy. A retained local rule produces an
intentional difference.

A successful check means selected file inventory, contents and executable bits match that source (executable-bit comparison is omitted on Windows). It does not validate the semantic quality of the source rules, activate CI, establish adoption precedence, or prove host instructions were merged correctly. Review those separately. No imported code or instructions are executed by the helper.

A failed or interrupted copy can leave its **new** destination incomplete. The tool never deletes or repairs a target and refuses retries into existing directories. Inspect the failed copy and clean up only the directory owned by that attempt, or choose a fresh staging path. Do not reset unrelated project changes.

### Integrate host entry points deliberately

After snapshot verification, merge a small block like this into the existing host `AGENTS.md` and, when used, `.github/copilot-instructions.md`. Keep all existing constraints, project commands and provenance; reconcile any conflicts explicitly in the adoption decision/overlay before making the kit a baseline.

```markdown
## Governance baseline

- Kit root: `vendor/AI_governance/`.
- Selected bundles and upstream commit: record the reviewed selection and full SHA here.
- Read `vendor/AI_governance/AGENTS.md` and its core references as applicable.
- For non-trivial work apply AI_RULES §6.5 in existing task evidence. Follow the
  project's adopted verification controls; use the kit method selector when needed.
- Kit-document references resolve under that kit root; project source, test commands,
  task paths, project ADRs and the active local overlay resolve from this project.
- Existing project instructions remain in effect; approved policy overrides are
  recorded explicitly in `governance/LOCAL_OVERLAY.md`.
```

Replace the selection/SHA instruction with actual values during integration. Add project README links to the imported daily enforcement and ADR template using the real kit-root prefix. Keep the imported snapshot unchanged and put project decisions/overrides outside it; otherwise the source comparison will intentionally fail.

### Post-import enforcement setup

For `standard`/`full`, use the imported overlay template to create or merge the **project's** active overlay and declare CI Maturity (CM). Fetch the PR template and any chosen workflow from the same upstream revision; neither is silently included by the manifest. Preserve existing host files and adapt paths/triggers, including the prefix of any retained validator.

The upstream `doc-hygiene` job validates the **entire kit**. Its all-bundle manifest and cross-reference checks must not be copied into a partial adopter unchanged. Use the selected-source comparison above or the corresponding manual inventory review; check actual project links/provenance separately. See `usage/CI_STARTER_WORKFLOWS.md` §1 and `usage/ADOPTION_ENFORCEMENT_CONTRACT.md` for CM defaults. Product tests are introduced at CM1 when they exist, not invented during CM0 import.

Record adoption in the project's decision record: kit root, source SHA, manifest version, selected bundles, CI maturity, retained host constraints and any approved overrides. Confirm that the agent can find required baseline documents through the merged entry point, and that no host metadata/test command was replaced with the kit's own content.

### Opt-in work procedures

The copy bundles do not include the pinned Superpowers procedures, the
`governed-work` entry, or the project Spec Kit preset. `ci/import_bundle.py`
rejects symlinks, and the kit's active `.cursor/skills/` entries for those
procedures are symlinks. Do not put those symlinks in a bundle and do not
relax that check.

The documented Tier B entry procedure below installs only `governed-work`; it does
not copy the `.github/skills/` tree or install `speckit-*` / other Superpowers skill
entries. Treat those skills as unavailable unless separately installed and discovered
through the selected host.

Copy the shared pin once as regular files. Stop before the copy if the destination
already exists, including as a dangling symlink. From the adopter root, with `KIT`
set to a reviewed checkout:

```bash
set -euo pipefail
test ! -e vendor/superpowers/v7.1.0
test ! -L vendor/superpowers/v7.1.0
mkdir -p vendor/superpowers
cp -aL "$KIT/vendor/superpowers/v7.1.0" vendor/superpowers/v7.1.0
( cd vendor/superpowers/v7.1.0 && sha256sum -c SHA256SUMS )
```

A leftover `vendor/superpowers/v7.0.2/` tree is the previous pin path. Copy
`v7.1.0` as this first-copy block, point `governed-work` at the new path, then
remove the old tree after the sums check. Do not nest `v7.1.0` under `v7.0.2`.
The in-place upgrade block below only replaces an existing `v7.1.0` directory.

Then install one regular-file skill entry per selected IDE. Choose a documented path
explicitly; this block handles the two current adapters and fails closed for other names:

```bash
set -euo pipefail
test -d vendor/superpowers/v7.1.0
test ! -L vendor/superpowers/v7.1.0
( cd vendor/superpowers/v7.1.0 && sha256sum -c SHA256SUMS )
case "${GOVERNANCE_IDE:?Set cursor or vscode-copilot}" in
  cursor) SKILL_DEST=".cursor/skills/governed-work/SKILL.md" ;;
  vscode-copilot) SKILL_DEST=".github/skills/governed-work/SKILL.md" ;;
  *) printf 'Unsupported IDE adapter: %s\n' "$GOVERNANCE_IDE" >&2; exit 2 ;;
esac
test ! -e "$SKILL_DEST"
test ! -L "$SKILL_DEST"
mkdir -p "$(dirname "$SKILL_DEST")"
cp -L "$KIT/.cursor/skills/governed-work/SKILL.md" "$SKILL_DEST"
test ! -L "$SKILL_DEST"
```

Set `GOVERNANCE_IDE=cursor` or `GOVERNANCE_IDE=vscode-copilot` for each entry.
To add another IDE to the same checkout, keep the verified shared pin and run only
the entry block with a different supported destination. Never overwrite an existing
entry; review and merge local changes deliberately. Do not copy the other `.cursor/skills/`
symlinks. The entry file points at `vendor/superpowers/v7.1.0/`. Preserve host
`AGENTS.md`, IDE instruction files and `governance/LOCAL_OVERLAY.md`; merge reviewed
pointers rather than replacing them.

The Spec Kit preset is separate. Skip it for the one-task trial. Copy it only
when this project does not already resolve its own Spec Kit templates.

Copying the directory is not enough when `.specify/presets/.registry` already
exists. A valid registry lists the presets that are used; an empty `presets`
object is valid and does not scan the directory. The command below checks the
kit source and destination, copies the preset, then registers `ai-governance`
when that entry is not already present. A failed copy leaves the registry
unchanged. An existing `ai-governance` entry is left as it is. A second run
stops because the directory is already there. If an older copy left the
directory without a registry entry, move that directory aside and run the
command again.

```bash
set -euo pipefail
test -d "$KIT/.specify/presets/ai-governance"
test ! -e .specify/presets/ai-governance
test ! -L .specify/presets/ai-governance
mkdir -p .specify/presets
cp -aL "$KIT/.specify/presets/ai-governance" .specify/presets/ai-governance
python3 - <<'PY'
import json
from pathlib import Path

path = Path(".specify/presets/.registry")
if path.is_symlink() or (path.exists() and not path.is_file()):
    raise SystemExit("preset registry must be a regular file")
if path.is_file():
    data = json.loads(path.read_text(encoding="utf-8"))
else:
    data = {"schema_version": "1.0", "presets": {}}
if not isinstance(data, dict):
    raise SystemExit("preset registry root must be a mapping")
presets = data.get("presets", {})
if presets is None:
    presets = {}
if not isinstance(presets, dict):
    raise SystemExit("preset registry presets must be a mapping")
data["presets"] = presets
data.setdefault("schema_version", "1.0")
if "ai-governance" not in presets:
    presets["ai-governance"] = {
        "version": "1.0.0",
        "enabled": True,
        "priority": 10,
        "source": "project",
    }
path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
PY
```

Upgrade only after the new pin's own sums check. Stop before copying when
`v7.1.0.next` or `v7.1.0.prev` already exists, including as a dangling symlink.
An interrupted attempt that left a staging directory must be reviewed and removed
in a separate step before retrying:

```bash
set -euo pipefail
test -d "$NEW_KIT/vendor/superpowers/v7.1.0"
test ! -e vendor/superpowers/v7.1.0.next
test ! -L vendor/superpowers/v7.1.0.next
test ! -e vendor/superpowers/v7.1.0.prev
test ! -L vendor/superpowers/v7.1.0.prev
cp -aL "$NEW_KIT/vendor/superpowers/v7.1.0" vendor/superpowers/v7.1.0.next
( cd vendor/superpowers/v7.1.0.next && sha256sum -c SHA256SUMS )
mv vendor/superpowers/v7.1.0 vendor/superpowers/v7.1.0.prev
mv vendor/superpowers/v7.1.0.next vendor/superpowers/v7.1.0
```

Rollback is a separate command. Run it only when the previous pin is present.
It deletes the replaced tree only after that pin is back in place:

```bash
set -euo pipefail
test -d vendor/superpowers/v7.1.0.prev
test -d vendor/superpowers/v7.1.0
test ! -e vendor/superpowers/v7.1.0.rollback
test ! -L vendor/superpowers/v7.1.0.rollback
mv vendor/superpowers/v7.1.0 vendor/superpowers/v7.1.0.rollback
mv vendor/superpowers/v7.1.0.prev vendor/superpowers/v7.1.0
rm -rf vendor/superpowers/v7.1.0.rollback
```

### What is copied and what stays yours

| Path                                                 | Who owns it                                                                     |
| ---------------------------------------------------- | ------------------------------------------------------------------------------- |
| `vendor/superpowers/v7.1.0/`                         | Copied pin. MIT. Do not edit upstream files in place.                           |
| Cursor `.cursor/skills/` / Copilot `.github/skills/` | One copied `governed-work` entry per selected IDE; regular files, not symlinks. |
| `.specify/presets/ai-governance/`                    | Optional preset. Its command also registers it.                                 |
| Other `.cursor/skills/*` symlinks in the kit         | Not copied.                                                                     |
| `AGENTS.md`, `governance/LOCAL_OVERLAY.md`           | Host. The copy commands do not change them.                                     |
| spec-gates, Stop hook, `specify workflow run`        | Not part of the **procedure-only** copy block; see full stack below.            |

**Full stack (readopt + procedures + spec-gates + Stop + specify venv):** when an authorized
adopter trial needs all opt-in layers, confirm [Adoption scope, authorization, and hosts](../usage/ADOPTION_SCOPE_AND_HOSTS.md) (tier C), then follow
[`usage/FULL_OPT_IN_ADOPTION_PLAYBOOK.md`](../usage/FULL_OPT_IN_ADOPTION_PLAYBOOK.md) and
[`governance/experimental/spec_gates/OPT_IN_STACK.md`](../governance/experimental/spec_gates/OPT_IN_STACK.md)
with `install-opt-in-stack.sh` and host **`ADOPTER_VERIFY_COMMAND`**. That script is
experimental and not in import bundles.

The policy snapshot, when you want it, stays a separate import under
`vendor/AI_governance/` via the sections above. The procedure pin does not
bring that snapshot with it. A project with no kit snapshot can still run the
procedures. It does not gain the kit's rules by copying the pin.

If `vendor/superpowers/v7.1.0` already exists and differs from the kit, stop. Diff it.
Do not delete the overlay to make the copy succeed. Replace the pin only through the
upgrade block, which keeps the old tree as `v7.1.0.prev`. If the selected IDE entry
already exists, preserve it and merge manually; adding a different IDE entry does not
require recopying the pin.

### Activation

After the copy, verify that the selected host loads its entry: `.cursor/skills/` in
Cursor or `.github/skills/` in VS Code + Copilot. Presence on disk alone does not
prove activation. Documentation and registry wording do not require a red-green test.
A failing check uses `systematic-debugging` from the pin. Paths in the skill are from
the project root, not from `vendor/AI_governance/`. A disposable adopter can check the same paths with
`WorkProcedures.test_activation_smoke_after_opt_in_copy` in
`ci/gate_tests/test_work_procedures.py`.

**Intuitive execution (autonomous mandate adopters):** If the operator already
authorized inline AEP completion in `AGENTS.md`, add a supported route for the IDE
being used and test it with a fresh session. Cursor can use the **always-on** project
rule (`.cursor/rules/autonomous-aep-execution.mdc`, `alwaysApply: true`); the
full-stack installer copies the baseline rule when that file is absent. The candidate
template is not installed by default. VS Code + Copilot can
route through `.github/copilot-instructions.md` to `.github/skills/governed-work/SKILL.md`.
Do not claim always-on behavior in another IDE without host-specific evidence. See
[`OPT_IN_STACK.md`](../governance/experimental/spec_gates/OPT_IN_STACK.md)
§ Intuitive agent execution.

**Incomplete install:** Importing the kit bundle alone does not copy Superpowers,
spec-gates, Stop hooks, or the specify venv. Procedure-only copy without the pin
leaves `vendor/superpowers/v7.1.0` missing. After any partial step, run
`bash governance/experimental/spec_gates/check-opt-in-stack.sh` (from a checkout
that includes the experimental scripts, or copy the script from the kit) and fix
every `[missing]` / `[gap]` line before expecting workflow or inline-AEP behavior.
The installer prints the same report after a successful stack install.

### One live-project trial

Use a repository you are allowed to edit. Write the task and the acceptance
observation before the agent starts. Do not install spec-gates, do not wire a
Stop hook, and do not drive the trial with `specify workflow run`.

Merge the common mandate into existing `AGENTS.md` and add a route in each selected
IDE's existing instruction file. Do not replace host files:

```markdown
## Governed work trial

- Pin: `vendor/superpowers/v7.1.0/` (MIT).
- Cursor entry: `.cursor/skills/governed-work/SKILL.md`.
- VS Code + Copilot entry: `.github/skills/governed-work/SKILL.md`; route to it from `.github/copilot-instructions.md`.
- Kit policy, if present: `vendor/AI_governance/` or `constitution/`. This file and `governance/LOCAL_OVERLAY.md` stay in force.
- One task. Do not commit, push, or deploy unless the task says so.
```

In each IDE, ask the agent to load the corresponding skill and do the one task.
Record which entry was discovered and the verification result. Stop the trial if it
asks to continue work the task already allowed, repeats a finished edit, or
reviews `HEAD~1` while the change is still uncommitted.

Remove only the trial's `vendor/superpowers/v7.1.0/`, selected IDE skill entries,
optional `.specify/presets/ai-governance/`, and merged pointers. The disposable copy,
repeat refusal, and upgrade/rollback checks are `ci/gate_tests/test_work_procedures.py`.
They are not a result from a named downstream repository.

### Re-adoption

A project that already imported this kit is not a fresh directory. Do not point the first-import destination at the project root, and do not remove `vendor/AI_governance` so the first-import command will run again. Local edits inside that snapshot, host `AGENTS.md`, and `governance/LOCAL_OVERLAY.md` stay where they are.

**Kit licenses.** Root `LICENSE` and `LICENSE-CODE` belong to the host. A
re-adoption stages the kit's selected license files from the new pin. This
also applies when an older release tracked them without including them in the
bundle. If an active kit license differs from both the new pin and any
verified previous version, the importer stops before writing. Review that
change separately. The active tree stays untouched.

**Local rules.** Re-adoption reads those previous rules and writes a joined snapshot. It does not replace the active tree. A file that differs from the new kit is kept when the previous imported revision is unknown or when both sides changed. The kept bytes stay in the snapshot, and `vendor/AI_governance.readopt-report.md` includes the upstream text for that file. A file that matches the previous revision and differs only in the new kit is updated. A rule that was removed from the active snapshot stays removed when that previous revision still contains it. Without the previous revision, the report names every selected file the active snapshot no longer has, and the new snapshot contains the kit copy. Host instruction files are listed in the report and are not edited.

An older root-layout import, with `constitution/AI_RULES.md` and no `vendor/AI_governance` directory, keeps its root files in place. A selected file that still exists at the project root is joined into the snapshot, except the host paths `AGENTS.md`, `CHANGELOG.md`, `DEVELOPMENT.md`, `VERSIONING.md`, `.github/copilot-instructions.md`, and `governance/LOCAL_OVERLAY.md`. Those stay at the root. The separate license handling above also applies to a root-layout migration. The snapshot gets the kit copy, and the report says to merge that copy by hand. A selected file that is not at the project root is not treated as a deletion: the snapshot receives the kit copy. The report lists root files under the selected directories that are outside the new selection. A file that was only in the old snapshot stays there until a person switches trees; it is named in the report and is not copied into the new snapshot. `--readopt` does not accept `--check`. The check compares a directory with the kit source, so a kept local rule would look like a bad copy.

```bash
set -euo pipefail
: "${KIT_SOURCE:?Set the pinned upstream checkout path}"
: "${KIT_REVISION:?Set its reviewed full commit SHA}"
: "${PROJECT_ROOT:?Set the existing target project directory}"
test -d "$PROJECT_ROOT"
test "$(git -C "$KIT_SOURCE" rev-parse HEAD)" = "$KIT_REVISION"
git -C "$KIT_SOURCE" diff --exit-code HEAD --
KIT_IMPORT_JSON=$(mktemp)
trap 'rm -f "$KIT_IMPORT_JSON"' EXIT
yq -o=json '.' "$KIT_SOURCE/kit-manifest.yml" > "$KIT_IMPORT_JSON"
python3 "$KIT_SOURCE/ci/import_bundle.py" \
  --manifest-json "$KIT_IMPORT_JSON" --source "$KIT_SOURCE" \
  --destination "$PROJECT_ROOT" --bundle standard --readopt
```

When the full SHA of the earlier import is known, use this command instead of the one above. A SHA that is not a commit in the kit source stops the command before it writes:

```bash
set -euo pipefail
: "${KIT_SOURCE:?Set the pinned upstream checkout path}"
: "${KIT_REVISION:?Set its reviewed full commit SHA}"
: "${PREVIOUS_KIT_SHA:?Set the full SHA of the earlier imported kit revision}"
: "${PROJECT_ROOT:?Set the existing target project directory}"
test -d "$PROJECT_ROOT"
test "$(git -C "$KIT_SOURCE" rev-parse HEAD)" = "$KIT_REVISION"
git -C "$KIT_SOURCE" diff --exit-code HEAD --
KIT_IMPORT_JSON=$(mktemp)
trap 'rm -f "$KIT_IMPORT_JSON"' EXIT
yq -o=json '.' "$KIT_SOURCE/kit-manifest.yml" > "$KIT_IMPORT_JSON"
python3 "$KIT_SOURCE/ci/import_bundle.py" \
  --manifest-json "$KIT_IMPORT_JSON" --source "$KIT_SOURCE" \
  --destination "$PROJECT_ROOT" --bundle standard --readopt \
  --previous "$PREVIOUS_KIT_SHA"
```

`--destination` is the project root in this mode. The tool chooses `vendor/AI_governance` only when that path is absent, and `vendor/AI_governance.next` when a snapshot is already there. It refuses to replace either one. The example selects `standard`. Repeat every `--bundle` argument from the original import, including `architecture` or `research` when that import used them. Without `--previous`, every local difference is kept and the report carries the upstream text. After reading the report, a person switches to the new tree only in a separate reviewed step. Do not `rm -rf` the active snapshot as part of this command.

A second re-adoption run refuses to start when `vendor/AI_governance.readopt-report.md` already exists, when `vendor/AI_governance.next` already exists beside an active snapshot, or when `vendor/AI_governance.next` is present without an active `vendor/AI_governance` tree. Remove or rename the stale report and staged directory in a reviewed change before trying again. If the report could not be written after the snapshot was created, the tool removes that snapshot and nothing is left to switch to; run the command again from a clean state.

When both an active snapshot and legacy kit files still live at the project root, only the snapshot is joined. Root files outside the new bundle selection are not inventoried the way a pure root-layout import is. Move references to the snapshot or reconcile those root copies in a migration change before relying on the report alone.

For an existing pin, do not rerun its first-copy block. To add another IDE, run only the entry block with that IDE selected; it verifies the shared pin and stops if that IDE's entry already exists. A pin update uses the upgrade block, and only when `v7.1.0.prev` is absent. Rollback still requires that previous directory.

### Existing root-layout imports and updates

This layout change does not automatically migrate or delete an older import. Inventory ownership and local edits first. Prepare a new namespaced snapshot from the reviewed revision, compare old/new rules, and reconcile host entry points/overlays in a migration PR. Remove old kit copies only after proving they are kit-owned and that references have moved; preserve host-authored content and history.

For later updates, build and verify a fresh candidate directory outside the active kit root, then review old/new content and the host integration. Replacing the active snapshot is a separate reviewed update, not an overwrite mode of the importer. Local modifications indicate a fork/overlay decision; do not discard them to satisfy a byte comparison.

### Verify behavior after a governance upgrade

The update is incomplete until the active host instruction route, local overrides and
selected verification commands agree with the reviewed pin. Use
[Engineering Methods Adoption](ENGINEERING_METHODS_ADOPTION.md) to pilot one real task,
record the existing command's outcome, and decide what becomes a local requirement.
Old copies and forks do not receive new behavior automatically. A successful byte comparison
proves snapshot integrity only; it does not prove agent compliance or effective adoption.

## Option B: Git Submodule

Use when you want upstream updates.

High-level steps:

1. Add the reviewed source as a submodule at an unused kit-root path; preserve existing project files.
2. Merge host entry points using the kit/project-root distinction above. A submodule contains the whole upstream tree; declare which governance material is adopted, and do not use the selected-copy inventory check against an unfiltered submodule.
3. Decide whether CI gates live in the kit or your repo.

### When Submodule Is the Right Choice

Submodule is right when governance is a living dependency and you want improvements (new gates, clarified rules, better auditability) without re-copying.

### Operational Guidance (Submodule)

- Pin to a known commit SHA and update intentionally (e.g., monthly).
- Treat governance updates like dependency updates:

  - create a PR
  - run your doc/CI checks
  - review diffs to rules/gates carefully

- Keep project-specific overlays in your repo (not inside the submodule), so updates stay mergeable.

### Common Failure Modes (Submodule)

- Teams “vendor” a second copy and stop updating the submodule.
- Teams edit inside the submodule path locally (changes get lost or conflict).

## Option C: Fork

Use when you want a customized governance baseline.

### When Fork Is the Right Choice

Fork is right when your organization will maintain a long-lived variant:

- different enforcement constraints
- different audit requirements
- different required output formats

### Common Failure Modes (Fork)

- Fork diverges without a clear policy for upstream cherry-picks.
- Teams over-customize early and lose the benefits of a shared baseline.

## Where Architecture Is Defined (For the AI)

This kit is architecture-neutral by default. The selected architecture (and any hybrids) is defined by:

- `architecture/ARCHITECTURE_DECISION_FRAMEWORK.md` (decision + hybrid rules)
- ADRs written in `adr/` using `adr/ADR_TEMPLATE.md`

Enforcement is style-agnostic and expressed as boundary rules (core vs boundary contracts vs integration boundaries) in:

- `constitution/AI_RULES.md`
- `ci/ARCHITECTURE_GATES.md` and `ci/TEST_GATES.md`

## Related Documents

- `kit-manifest.yml`
- `usage/ADOPTION_BUNDLES.md`
- `VERSIONING.md`
- `README.md`
- `usage/ADOPTION_ENFORCEMENT_CONTRACT.md`
- `usage/GOVERNANCE_WAIVERS.md`
- `usage/LOCAL_OVERLAY_AND_PRECEDENCE.md`
- `usage/FOR_EXISTING_PROJECTS.md`
- `usage/HOW_TO_USE_WITH_COPILOT.md`
- `adr/ADR_TEMPLATE.md`
