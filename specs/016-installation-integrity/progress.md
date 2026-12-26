# AEP-016 progress

- Plan: `specs/016-installation-integrity/aep.md`
- Branch: `fix/016-installation-integrity`
- Base: `docs/016-017-installation-and-release` at `daf2dc68c85a6e2ee182060b6f895944bccc728e` (tree `e5628bd1e74822c22aafe08811fc68f13fd94130`)
- PR #110: open, not merged. Working tree was clean on `main`; no unrelated WIP to preserve.
- Overlay rows loaded: first-import destination refusal; symlink is not a snapshot; re-adoption writes the joined snapshot only.

## Baseline reproduction (public scripts, disposable projects)

Environment: Linux, Python 3.13.5, Git 2.47.3. Host `cosign` absent. Temporary `HOME`. Kit source `daf2dc6`.

| ID   | Command / input                                                                           | Observed                                                                                                                             |
| ---- | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| P0.1 | Old `standard + research` snapshot, installer with no flags, then `--switch-snapshot`     | Call 1 exit 0, `.next` and report written, active tree unchanged. Call 2 exit 1: `remove or switch vendor/AI_governance.next first`. |
| P0.1 | Direct `--switch-snapshot` with no candidate, occupied `.prev` sentinel, unrelated report | Restaged, replaced the report, lost `.prev` sentinel, activated a new snapshot, wrote host hooks, then `install: cosign required`.   |
| P0.2 | Direct `true`, `:`, `exit 0`                                                              | Exit 2, no PASS evidence.                                                                                                            |
| P0.2 | Saved generated wrappers for those three commands                                         | Exit 0 and `PASS`.                                                                                                                   |
| P0.2 | `--bootstrap` with `ADOPTER_VERIFY_COMMAND=true`                                          | Exit 0; overlay recorded `true`.                                                                                                     |
| P0.3 | Fresh full install without `cosign`                                                       | Exit 1 `install: cosign required` after 515 host paths, including wrapper, hooks and VS Code tasks.                                  |
| P0.4 | Checker on that partial tree                                                              | Default exit 0, `install usable with 3 advisory gap(s)`. Strict exit 1 with the same summary.                                        |
| P0.4 | Valid `v7.1.0` pin with preserved skills pointing at missing `v7.0.2`                     | Both editor entries marked `[ok]`.                                                                                                   |

## Ruling

- Staging an existing snapshot does not require projection tools. A later `--switch-snapshot` or a fresh full install does. Cost if wrong: a host without `cosign` could not review a candidate.
- The documented explicit command `bash ci/adopter_task_acceptance_cmd.sh` must apply the same no-op rule as the saved route. Cost if wrong: a legacy wrapper could still record PASS.

`Ruling:` clone fixtures must materialize the index; otherwise they exercise committed HEAD rather than the repair. Cost if wrong: a false pass or false fail.

## After repair

Focused suite: 55 tests OK. Full gate suite: 296 tests OK, no skips reported. Public-script replay used a disposable clone of the staged repair, temporary homes and Git projects.

| ID   | After repair                                                                                                                                                                                                                                                                                                                                                                                     | Control                                                                                                                                   |
| ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------- |
| P0.1 | First call staged `.next` and the report from the signed `v1.0.1-manifest` snapshot, exit 0, active tree unchanged. Switch without `cosign` left the candidate intact. Stubbed projection then activated the reviewed candidate, kept `.prev` and the report. Documented rollback restored the old bytes. Missing candidate exited 1 and left an occupied `.prev` and leftover report untouched. | Local policy edit, deliberate deletion and host `AGENTS.md` survived staging.                                                             |
| P0.2 | Installer `--bootstrap` with `true` exited 1 and wrote nothing. Direct, saved and documented-wrapper `true`, `:`, and `exit 0` exited 2 with no PASS evidence. A real passing unittest exited 0 and a failing assertion exited 1 on the saved route.                                                                                                                                             | Absent override still falls back to a real saved command. `--bootstrap` still completed with a real command and without projection tools. |
| P0.3 | Fresh full install without `cosign` exited 1 and left only the original host files.                                                                                                                                                                                                                                                                                                              | Unit tests also hid `unzip` and `jq` one at a time before writes.                                                                         |
| P0.4 | Missing Spec Kit venv or projected verifier produced `incomplete Tier C` and exit 1 for default and `--strict`. Stale Cursor and VS Code entries naming `v7.0.2` were reported and left unchanged.                                                                                                                                                                                               | Profile reminders and unverified native dispatch remained advisory.                                                                       |

Limitations: this repair pass did not run a live download install. The successful public-script switch continuation used stubbed projection tools. A real Tier C install remains an AEP-017 check. Release remains on hold pending that candidate evidence.

## Related Documents

- [AEP-016 execution plan](aep.md)
- [Repair evidence](../../usage/AUDIT_REPORT.md#repair-evidence-2026-12-26)
