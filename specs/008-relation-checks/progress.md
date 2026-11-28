# Relation checks — progress

Plan: `tasks.md`  
AEP: `aep.md`  
Spec: `spec.md`

## Task log

| Task                            | Status   | Notes                                                                                                                                                                                                                                                                                                                                                           |
| ------------------------------- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 ADR-0020                      | complete | `adr/ADR_0020_Local_Oracle_Relations.md`. No commit. Scratch ledger: commits 73acf73..73acf73, content check printed the decision sentence.                                                                                                                                                                                                                     |
| 2 Metamorphic relation          | complete | `ci/gate_tests/test_bundle_relations.py` and the metamorphic section. First run already OK: the relation locks existing `resolve_paths`. `resolve_paths` was not changed. Scratch: `python3 -m unittest ci.gate_tests.test_bundle_relations -q` → OK.                                                                                                           |
| 3 Token cross-check             | complete | RED: `ModuleNotFoundError: ci.spec_token_check`, then `[] != ['checker-present']`. GREEN: the task command → OK. Task 3: Ruling: `current_spec_findings` skips `test_*.py` so the test file's key names are not the checker — the spec says the module is the reason. Cost if wrong: a comment in a non-test module with both keys still counts as the checker. |
| 4 Resume hash                   | complete | RED: `ModuleNotFoundError: ci.resume_ledger`, then `False is not true` on `resume_hash_is_executable`. GREEN: the task command → OK.                                                                                                                                                                                                                            |
| 5 Skill-copy parity             | complete | RED: `ModuleNotFoundError: ci.skill_copies`, and `True is not false` on `parity_check_exists`. GREEN: the task command → OK (4 tests).                                                                                                                                                                                                                          |
| 6 Procedure index and follow-up | complete | Selector row, glossary entry, changelog bullet, three paragraphs, external follow-up. Verdict sentences kept: `test_verdict_records_redundant_products_for_every_seed` → OK. Task 6: Ruling: documentation, no red-green cycle. Cost if wrong: a wording miss is not caught by the verdict test.                                                                |
| 7 Ledger of execution           | complete | Fresh run below. No commit.                                                                                                                                                                                                                                                                                                                                     |

The four checks are implemented and uncommitted. HEAD remains `73acf7385a83e93c30a47d1e5461b0cf3b645818`.

Task 7 verification, one command, exit 0:

```text
PASS: READY declaration shape; authority, feasibility, and results still require review
Ran 24 tests in 0.421s
OK
```

Command: `python3 ci/validate_aep.py < specs/008-relation-checks/aep.md && python3 -m unittest ci.gate_tests.test_bundle_relations ci.gate_tests.test_spec_token_check ci.gate_tests.test_resume_ledger ci.gate_tests.test_skill_copies ci.gate_tests.test_bebugging_seeds -q`

Task 2: Ruling: the bundle test passed on the first run because it locks existing `resolve_paths` — there was no new production function to fail first. Cost if wrong: a test that cannot fail would still print OK; the plant fixture asserts `not-monotone`, which is the failing control.

Final review: fresh reviewer 45c94dbd-c265-47dc-b370-ba504ce600da, read-only, no session history. No critical findings. Important findings fixed in one pass. No second review. No commit. Scratch workspace `.superpowers/sdd/tasks-008-relation-checks/` stays, because the skill deletes it only after the fixes are committed.

Final: fixed symlink-blind parity — `test_difference_behind_a_symlinked_directory_is_reported` RED `[] != ['procedures/SKILL.md']`, then GREEN after `os.walk(..., followlinks=True)`. Suite `python3 -m unittest discover -s ci/gate_tests -q` → 214 tests OK.

Final: fixed last ledger line wins — `test_the_later_record_for_a_path_wins` RED `['a.txt'] != []`, then GREEN. The two-line benign test passed on the first run because per-line comparison already kept a matching neighbor quiet.

Final: fixed seed tests call `stale_paths` and `differing_shared_paths`. Those asserts passed on the first run because the functions already matched the plants. Cost if wrong: a presence scan can still go green from a comment; the plant asserts fail if the functions return the wrong paths.

Final: Ruling: directory symlinks are shared paths — the 2026-11-28 "19 files only under .github" count came from `Path.rglob`, which does not descend into links — seven links point at the pinned procedures and following them makes 39 files on both sides. Cost if wrong: a symlink cycle is cut by realpath, so a looped tree is not fully walked.

Final: Ruling: the last sha256 line for a path wins — a later matching line clears an older mismatch, which is how a ledger records a rerun. Cost if wrong: a mistaken later line hides an earlier mismatch.

Final: Ruling: token lists stay exact — no case or whitespace folding. Cost if wrong: `Req-Keep` and `REQ-KEEP` are reported as drift.

Final: Ruling: no repository scan for `REQ-` tokens — prose specs are not a token registry. Cost if wrong: a requirement that exists only in a spec file is not reported.

Final: Ruling: no YAML reader — the relation stays on `resolve_paths` plus the text lock. Cost if wrong: a manifest edit that keeps the edge words and changes structure can still pass the text lock.

Final: Ruling: identical file lists are not required — a path that is on only one side after links are followed stays quiet. Cost if wrong: a missing copy of a pinned procedure is not a parity failure.

Final: Ruling: live feature ledgers are not suite fixtures — a stale `specs/001` hash does not fail CI. Cost if wrong: historical drift is invisible to this suite.

Final: Ruling: only the `` - `path` sha256 `hex` `` line form is parsed — a `*` bullet stays quiet. Cost if wrong: a ledger that uses another bullet is treated as having no records.

Final: Ruling: `ci/run_task_acceptance_check.sh` was not run — the operator did not ask to push or merge. Cost if wrong: the wrapper's evidence file is absent; the unittest output above is the record.

Final: Ruling: "three techniques" and four modules stay as written — technique 2 is the token check plus the resume hash. Cost if wrong: a reader counts four modules and looks for a missing technique.

Review minors, 2026-11-28, fixed before commit:

- A listed path that raises `FileNotFoundError` is stale. RED: `FileNotFoundError: gone.txt`. GREEN: `test_a_listed_file_that_cannot_be_read_is_stale`.
- `relation_errors` takes a resolver. RED: `TypeError: relation_errors() takes 1 positional argument but 2 were given` for the idempotent and exclude plants. GREEN: both tests.
- `bundle_block` stops at a top-level key. RED: block still contained `top:`. GREEN: `test_bundle_block_stops_before_a_top_level_key`.
- `resume_hash_is_executable` skips `test_*.py`. RED: `True is not false` on a test-only tree. GREEN: `test_resume_hash_scan_ignores_test_modules`.
- The parity plant now also writes `only-right.txt`. That assert passed on the first run because a one-sided path was already quiet.
- `adr/README.md` lists ADR-0018, ADR-0019, and ADR-0020.
- The glossary entry now starts with "Checking". The method-selector row already matched the column widths (67, 130, 78, 88).

Focused rerun after those fixes: `python3 -m unittest ci.gate_tests.test_resume_ledger ci.gate_tests.test_bundle_relations ci.gate_tests.test_skill_copies ci.gate_tests.test_bebugging_seeds ci.gate_tests.test_spec_token_check -q` → 32 tests OK.

Fix-pass verification: `python3 ci/validate_aep.py < specs/008-relation-checks/aep.md` → `PASS: READY`. Focused unittest → 27 tests OK. `python3 -m unittest discover -s ci/gate_tests -q` → 214 tests OK.

Declaration check: `python3 ci/validate_aep.py < specs/008-relation-checks/aep.md` → exit 0, `PASS: READY declaration shape; authority, feasibility, and results still require review`.

Ruling: no commit for the plan files unless the operator asks. Upstream task lists that say "commit" are not authorization.

Ruling: stay on this checkout (`main` at `73acf73`) — the operator assigned it by executing the AEP here — no worktree. Cost if wrong: uncommitted edits sit on `main`'s working tree; history is unchanged because commit is still not authorized.

Pre-flight: Task 3's `cross_check` keys are what `current_spec_findings` searches for; Task 4's docstring phrases are what `resume_hash_is_executable` searches for; Task 5's two `read_bytes()` strings are what `parity_check_exists` searches for. No signature conflict. Task 6 names those modules. Overlay: no Load when row matches these paths. `ci/import_bundle.py` is called and not edited.

Task 1: Ruling: documentation task, no red-green cycle — governed-work skips TDD for an ADR. Cost if wrong: a malformed ADR still passes a phrase check; review reads the file.
