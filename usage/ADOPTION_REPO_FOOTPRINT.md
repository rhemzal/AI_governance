# Adoption footprint: file counts and repo impact by tier

_Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance)._

Operators often see **hundreds of new or changed paths** after adoption and ask whether
that is an install defect. It usually is not: the footprint grows with the adoption tier,
bundle selection, and how the kit is stored. This page maps **tier → tracked paths →
behavioral impact** so adopters can set expectations before review and commit.

**Related:** [Adoption scope, authorization, and hosts](./ADOPTION_SCOPE_AND_HOSTS.md)
(tiers A–C), [Adoption bundles](./ADOPTION_BUNDLES.md) (bundle contents),
[HOW_TO_IMPORT](./HOW_TO_IMPORT.md) (copy, submodule, and fork mechanics), and
[FULL_OPT_IN_ADOPTION_PLAYBOOK.md](./FULL_OPT_IN_ADOPTION_PLAYBOOK.md) (Tier C sequence).

Counts describe Git-tracked paths, not every file visible in a working tree. Existing
host files may be modified rather than added; re-adoption diffs may be much smaller
than the installed snapshot; ignored local tools are not tracked.

---

## Summary by tier

Links to upstream tools and studies open the public source for browsing.
For setup or verification, use the matching files from your pinned kit checkout.

The table assumes **copy mode** for the kit snapshot. Bundle counts are the number of
regular tracked files resolved by [`ci/import_bundle.py`](../ci/import_bundle.py) from
[`kit-manifest.yml`](../kit-manifest.yml) at the revision shown in the table.

| Tier                                          | What lands in the project repo                                                                                        | Typical tracked-path count                                                                                                                                                                                                               | Main behavioral impact                                                                                                                                                                                                                |
| --------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **A — Project-agnostic governance baseline**  | Selected `vendor/AI_governance/` bundle; merge a host entry point and create or update the project overlay as needed. | Snapshot only: **minimal 16**, **standard 140**, **standard + architecture 175**, **standard + research 300**, **full 340** files at revision `677b9d4`. Host-file edits may add changed paths.                              | Kit governance text and references become available. **No** project-local spec-gates runtime or commit/Stop enforcement.                                                                                                              |
| **B — IDE-routed agent procedures**           | Tier A + `vendor/superpowers/v7.1.0/` + one native `governed-work` entry per selected IDE.                            | Tier A **+ 22** files in the v7.1.0 pin **+ one entry per IDE** (about **23** for one IDE; **24** for two). Existing host instructions are merged, not replaced.                                                                         | Agents can route through procedures such as `executing-plans`; **does not** install spec-gates, commit gates, or a Stop hook by itself. See [HOW_TO_IMPORT: Opt-in work procedures](./HOW_TO_IMPORT.md#opt-in-work-procedures). |
| **C — Host-integrated verification workflow** | Tier A + B + projected `.specify/gates/`, host Stop adapter, workflow acceptance, and `ci/*` wrappers.                | A full **standard + research** copy adoption is commonly **~400–550+** tracked paths, depending on host and runtime projection. `.specify/` often contributes **~140–180** paths; a tracked local `.tools/specify-venv/` adds many more. | Git and supported agent-stop boundaries can run verification; workflow acceptance invokes the chosen real shell command. This adds ongoing gate, toolchain, and pin-maintenance costs.                                                |

The sample counts describe the revision shown in the table. Adding a file under a selected directory changes the result even when the manifest itself stays unchanged. Count your own verified copy before planning an upgrade.

One observed existing-repo Tier C migration with `standard + research` changed **499
paths**: 290 snapshot files were added, one prior submodule gitlink was removed, and
208 other integration/update paths changed. This is an example, not a universal total;
the starting tree and adoption method affect the diff.

Tier B's `.cursor/skills/governed-work/` is the Cursor example. VS Code + Copilot uses
`.github/skills/governed-work/`; add one entry per IDE while sharing the same pin.
Optional presets or always-on IDE rules are not included in the Tier B count. Tier C's
documented native Stop integrations are host-specific; configured files alone do not
prove native dispatch.

---

## Footprint by adoption method

The kit documents three options in [HOW_TO_IMPORT](./HOW_TO_IMPORT.md): copy, Git
submodule, and fork. **Copy vs submodule determines how many kit paths the target
repository tracks. A fork determines who owns the source changes; it is not a storage
layout.**

| Adoption method            | Tier A paths in the target repository                                                                                                                                                                    | Tier B and C additions                                                                                                                                                                                               | Target-repo impact and maintenance                                                                                                                                            |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Copy a selected bundle** | Every selected snapshot file is an ordinary path under `vendor/AI_governance/`; use the bundle counts above. A re-adoption commit may change only a subset.                                              | Tier B adds the procedure pin and IDE entry. Tier C adds the projected runtime, host adapters, workflow, acceptance runner, and policy. A full `standard + research` Tier C copy is often **~400–550+ total paths**. | Largest ordinary diff. Review the snapshot, host-file merges, policy, and executable gates separately. Updates are reviewed as snapshot changes.                              |
| **Git submodule**          | Usually one gitlink path plus one `.gitmodules` path (new or modified). The checked-out kit files are inside the submodule and **do not** appear as hundreds of ordinary paths in the superproject diff. | Tier B and C project-owned files still land in the superproject. A full stack commonly adds about **~170–250 Tier B/C and host-integration paths**, plus the submodule entry; this is host- and release-dependent.   | Smaller superproject diff, but clones must initialize/update the submodule. Review the pinned SHA and contents in the submodule separately; a pin update changes the gitlink. |
| **Fork**                   | No separate count: if the fork is copied, use the Copy row; if it is added as a submodule, use the Submodule row.                                                                                        | Tier B/C counts follow the chosen storage method; local fork changes may alter the selected inventory.                                                                                                               | The target repo also takes on fork divergence and upstream merge/cherry-pick decisions. State which fork revision is authoritative.                                           |

These are different views of the same tree. `git status` in a superproject counts a
submodule as a gitlink, while a filesystem listing inside that checkout sees the
submodule's files. Do not compare those numbers as though they measured the same
thing. Also separate **installed snapshot size** from **paths changed by an update**.

---

## Why Tier C inflates the diff

Full opt-in is designed to be **reproducible**: the project keeps a pinned policy
snapshot, a pinned procedure pin, and a vendored spec-gates runtime (projected under
`.specify/gates/`). That necessarily adds many small files such as shell helpers, JSON
schemas, and hooks.

Rough components (not additive strict sums — paths can overlap):

| Area                                  | Role                                                                         | Typical scale                                                                                                                                                  |
| ------------------------------------- | ---------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `vendor/AI_governance/`               | Imported kit snapshot ([bundles](./ADOPTION_BUNDLES.md)).                    | See the [sample inventory](#summary-by-tier). Recompute for your revision. |
| `vendor/superpowers/v7.1.0/`          | Pinned Superpowers tree.                                                     | 22 files at v7.1.0, plus one regular `governed-work` entry per selected IDE.                                                                                   |
| `.specify/gates/` and related         | Projected spec-gates runtime at the selected pin + hooks installed into `.git/hooks/`. | Often **~140–180** tracked files under `.specify/` (varies by upstream).                                                                                       |
| `.cursor/` or `.github/hooks/`        | Host Stop adapter, hook config, rules, and skills overlays.                  | Often ~20–35 files for Cursor; Copilot uses a different, host-specific path and count.                                                                         |
| `.claude/`                            | Merged agent hooks from projection.                                          | Often single-digit to low tens.                                                                                                                                |
| `governance/experimental/spec_gates/` | Adapter scripts + `policy.adopter.json`.                                     | Often ~10–20 files.                                                                                                                                            |
| `ci/`                                 | `adopter_task_acceptance_cmd.sh`, `run_task_acceptance_check.sh`, helpers.   | A few files.                                                                                                                                                   |

**Local tool root:** `.tools/specify-venv/` holds the pinned Spec Kit CLI. It is many
files and may appear in `git status` unless the host adds `.tools/` to `.gitignore`;
the stack check expects that venv to exist for `specify workflow run`
([OPT_IN_STACK.md](https://github.com/rhemzal/AI_governance/blob/main/governance/experimental/spec_gates/OPT_IN_STACK.md)). Teams that
gitignore it trade a smaller repo for a per-clone `uv` / reinstall step.

---

## Impact classes

Use this when reviewing a large diff:

1. **Policy and enforcement (high)** — `.specify/gates/policy.json`, Git hooks,
   `verify.sh`, Stop hook, and `ci/adopter_task_acceptance_cmd.sh`. These tie commit,
   stop, or workflow events to `ADOPTER_VERIFY_COMMAND`.
2. **Pin and reproducibility (high for maintenance)** — `vendor/AI_governance/` and
   `vendor/superpowers/`; bump through reviewed readoption or pin changes.
3. **Agent UX (medium)** — IDE rules and skills; these affect defaults, not CI, unless
   the host wires them into enforcement.
4. **Documentation-only under the kit root (lower merge-conflict risk)** — most of the
   governance snapshot is reference text, but snapshot updates still need review.

---

## Reducing footprint

- **Prefer Tier A or B** if you do not need spec-gates, Stop, and workflow acceptance
  ([ADOPTION_SCOPE_AND_HOSTS.md](./ADOPTION_SCOPE_AND_HOSTS.md)).
- **Shrink Tier A** by choosing `minimal` or `standard`; add `architecture` or
  `research` only when needed ([ADOPTION_BUNDLES.md](./ADOPTION_BUNDLES.md)).
- **Choose submodule storage** when reducing ordinary vendor paths in the target repo
  matters more than a self-contained checkout. This does not remove Tier B/C
  project-owned files or their review burden.
- **After Tier C**, if `.tools/specify-venv/` should not be tracked, add `.tools/` to
  `.gitignore` and document the local `uv` / reinstall step in `DEVELOPMENT.md` or the
  overlay. Clones then need that step before `specify` is available.

---

## Related Documents

- [OPT_IN_STACK.md: Files produced in the host repo](https://github.com/rhemzal/AI_governance/blob/main/governance/experimental/spec_gates/OPT_IN_STACK.md#files-produced-in-the-host-repo)
- [OPT_IN_STACK.md: Installation completeness](https://github.com/rhemzal/AI_governance/blob/main/governance/experimental/spec_gates/OPT_IN_STACK.md#installation-completeness) (`check-opt-in-stack.sh` gaps)
- [ADR-0017](../adr/ADR_0017_Opt_In_Stack_Installer_Template.md) — opt-in installer template and scope
