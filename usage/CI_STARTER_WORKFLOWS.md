# CI Starter Workflows (Reference Implementations)

_Provenance: This document originates from the AI_governance kit (https://github.com/rhemzal/AI_governance). If you copied it into another repository, keep this line to preserve traceability._

This guide provides **ready-to-copy GitHub Actions starter examples** for the gate categories in this kit.

These are **reference implementations**, not mandatory stack-specific prescriptions. Adapt tooling, commands, and paths to your repository.

**Kit repo living reference:** `.github/workflows/doc-hygiene.yml`, `aep-advisory.yml`, `adr-required.yml`, `doc-delta-advisory.yml`, `governance-waiver-advisory.yml` (inline shell/Python + `yq` + `lychee`; AEP uses a Python standard-library reference validator).

Adopters adapt selected `run:` blocks and project paths deliberately. Kit-wide catalog checks are maintainer-only. The scoped snapshot importer/checker (ADR-0010) and AEP validator (ADR-0009) must each match the pinned kit revision; keep imported kit files separate from host-owned workflow/template entry points.

## 1) Documentation hygiene gate (starter)

Use this project-owned pattern after the selected import has been verified as in `usage/HOW_TO_IMPORT.md`. Do not transplant the upstream all-bundle job into a partial import. Merge with an existing host workflow instead of overwriting it:

```yaml
name: doc-hygiene
on:
  pull_request:
    paths: ["**.md", "**/kit-manifest.yml"]
  push:
    branches: [main]
    paths: ["**.md", "**/kit-manifest.yml"]

concurrency:
  group: doc-hygiene-${{ github.ref }}
  cancel-in-progress: ${{ github.ref != 'refs/heads/main' }}

jobs:
  hygiene:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4

      - name: Provenance banners (import targets)
        run: |
          set -euo pipefail
          fail=0
          KIT_ROOT=vendor/AI_governance
          test -d "$KIT_ROOT/constitution" || { echo 'Missing imported baseline'; exit 1; }
          while IFS= read -r f; do
            head -c 500 "$f" | grep -q 'Provenance' || { echo "Missing Provenance: $f"; fail=1; }
          done < <(find "$KIT_ROOT/constitution" -name '*.md' -type f)
          exit "$fail"

      - name: Markdown link check (hub docs)
        uses: lycheeverse/lychee-action@v2
        with:
          args: --no-progress './README.md'
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}

      # Verify the declared selected copy against its pinned source (section 1b).
      # The upstream all-bundle catalog check is NOT an adopter check.
```

This example intentionally path-filters to documentation and manifest changes. Do not configure this workflow as an unconditional required status check: GitHub leaves the check pending when a workflow is skipped by path filters ([GitHub documentation](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/skip-workflow-runs)). Where branch protection or an equivalent required-status feature is unavailable, the CM0 gate can be evidenced through the PR/manual checklist; a paid GitHub plan is not required by this kit. If an adopter chooses a required status, use an always-triggered check that reports on every PR and conditionally runs the hygiene work.

Gate context: `ci/DOC_GATES.md` (D1–D3, D5). This minimal example checks provenance and hub links; it does not copy the kit's D5 PR-body overlap/consolidation review check. At CM2, record the D5 review as advisory evidence; at CM3, adapt the corresponding link and review-evidence check. Section 1b describes selected-bundle verification. This example does not detect semantic duplication of normative rules (D1); use the CM3 review evidence in `usage/ADOPTION_ENFORCEMENT_CONTRACT.md`. Manual checklist: `DEVELOPMENT.md`. Matrix: `usage/ENFORCEMENT_MATRIX.md`.

## 1b) Selected-bundle verification versus kit catalog checks

For an adopter, keep a clean checkout of the recorded upstream SHA available as `KIT_SOURCE`. Convert its manifest with yq v4.44.3 and invoke `ci/import_bundle.py --check` with the declared destination and **the same selected bundles** used at import, following `usage/HOW_TO_IMPORT.md`. Run it from the pinned source, not a potentially modified imported checker. It detects missing, changed and unexpected selected-copy files without writing to the project. A manual comparison is acceptable where the CM0 contract allows local evidence.

The upstream `.github/workflows/doc-hygiene.yml` intentionally checks all catalog bundles and bundled references in the complete kit repository. Retain that maintainer check upstream; do not require unselected architecture/research paths in minimal or standard adopters. It does not replace semantic review of required/optional context or project-owned links.

## 2) Deterministic test gate (fail-closed starter)

Set `TEST_COMMAND` to the repository's canonical non-interactive test command before enabling this job. The placeholder and common no-op commands fail instead of producing a green check.

```yaml
name: deterministic-tests
on: [pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 20
    steps:
      - uses: actions/checkout@v4
      - name: Run deterministic tests (non-interactive)
        timeout-minutes: 15
        env:
          TEST_COMMAND: REPLACE_WITH_REPO_LOCAL_TEST_COMMAND
        run: |
          set -euo pipefail
          case "${TEST_COMMAND:-}" in
            ""|REPLACE_WITH_*|true|":"|"exit 0")
              echo "::error::Set TEST_COMMAND to the repository's real test command." >&2
              exit 2
              ;;
          esac
          timeout 600s bash -euo pipefail -c "$TEST_COMMAND"
          echo "PASS: deterministic test command completed."
```

## 3) Boundary integrity gate (fail-closed starter)

Set `BOUNDARY_CHECK_COMMAND` to a real check for the project's declared dependency rules. Do not enable this as a required check until the boundaries and the check are defined; the placeholder fails closed.

```yaml
name: boundary-integrity
on: [pull_request]
jobs:
  boundary:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      - name: Run boundary checks
        timeout-minutes: 10
        env:
          BOUNDARY_CHECK_COMMAND: REPLACE_WITH_REPO_BOUNDARY_CHECK
        run: |
          set -euo pipefail
          case "${BOUNDARY_CHECK_COMMAND:-}" in
            ""|REPLACE_WITH_*|true|":"|"exit 0")
              echo "::error::Set BOUNDARY_CHECK_COMMAND to a real boundary check." >&2
              exit 2
              ;;
          esac
          timeout 600s bash -euo pipefail -c "$BOUNDARY_CHECK_COMMAND"
          echo "PASS: configured boundary check completed."
```

Full stack-specific inline examples: `usage/BOUNDARY_GATE_RECIPES.md` and below.

### 3a) Python — static forbidden imports (inline)

Same check and limitations as `usage/BOUNDARY_GATE_RECIPES.md`; configure the root and forbidden components before adoption.

```yaml
- name: Python boundary syntax check (example)
  run: |
    set -euo pipefail
    python3 - <<'PYTHON'
    import ast
    import os
    import tokenize
    from pathlib import Path

    # Adapt the root and forbidden module components to the declared boundaries.
    root = Path("src/myapp/domain")
    forbidden = {"infra", "adapters"}
    if not root.is_dir() or root.is_symlink():
        raise SystemExit(f"Invalid source directory: {root}")

    def scan_error(error):
        raise error  # os.walk otherwise ignores directory-read failures

    count = 0
    violations = []
    for directory, dirs, files in os.walk(root, onerror=scan_error):
        dirs.sort()
        for name in sorted(dirs + files):
            if (Path(directory) / name).is_symlink():
                raise SystemExit(f"Unsupported source symlink: {Path(directory) / name}")
        for name in sorted(files):
            if not name.endswith(".py"):
                continue
            path = Path(directory) / name
            with tokenize.open(path) as source:
                tree = ast.parse(source.read(), filename=str(path))
            count += 1
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    imports = [alias.name for alias in node.names]
                elif isinstance(node, ast.ImportFrom):
                    imports = [node.module or ""]
                    imports += [(node.module or "") + "." + alias.name for alias in node.names]
                else:
                    continue
                if any(forbidden.intersection(name.split(".")) for name in imports):
                    violations.append(f"{path}:{node.lineno}: forbidden infrastructure import")
    if not count:
        raise SystemExit(f"No Python source files found: {root}")
    if violations:
        raise SystemExit("\n".join(violations))
    print(f"PASS: checked {count} Python source files")
    PYTHON
```

### 3b) TypeScript — dependency-cruiser (inline invoke)

```yaml
- name: TS boundary (dependency-cruiser)
  run: |
    set -euo pipefail
    npx --yes dependency-cruiser@16 --config .dependency-cruiser.cjs src
```

### 3c) Go — forbidden quoted import path (inline)

Conservative text tripwire; review the limitations in `usage/BOUNDARY_GATE_RECIPES.md` before using it as boundary evidence.

```yaml
- name: Go boundary path scan (example)
  run: |
    set -euo pipefail
    # Adapt the directory and escaped module prefix. This is a text scan, not a Go parser.
    ROOT=./pkg/domain
    test -d "$ROOT" || { echo "Missing source directory: $ROOT" >&2; exit 1; }
    SOURCE="$(find "$ROOT" -type f -name '*.go' -print -quit)"
    test -n "$SOURCE" || { echo "No Go source files found: $ROOT" >&2; exit 1; }
    status=0
    grep -rEn --include='*.go' '["`]example\.com/myapp/internal/infra(/[^"`]*)?["`]' "$ROOT" || status=$?
    case "$status" in
      0) echo "Boundary violation: domain references infrastructure" >&2; exit 1 ;;
      1) echo "PASS: no forbidden quoted import path found" ;;
      *) echo "Boundary scan failed (grep exit $status)" >&2; exit "$status" ;;
    esac
```

## 4) ADR check for architecture-impacting paths

Python 3 standard library and Git only. Set `GOVERNANCE_LEVEL` to the level declared by the project. At G3, a missing ADR warns but does not block; at G4, it blocks. G0–G2 do not require a formal ADR. The kit's own `adr-required.yml` is stricter maintainer dogfood and is not the adopter threshold policy. The comparison uses the PR base and tested merge revision. Full history makes both revisions available; a missing revision is a check failure.

```yaml
name: adr-required
on: [pull_request]
permissions:
  contents: read
jobs:
  adr:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
          persist-credentials: false
      - name: Check ADR evidence at the declared governance level
        env:
          GOVERNANCE_LEVEL: REPLACE_WITH_GOVERNANCE_LEVEL
          BASE_SHA: ${{ github.event.pull_request.base.sha }}
          HEAD_SHA: ${{ github.sha }}
        run: |
          set -euo pipefail
          python3 - "$BASE_SHA" "$HEAD_SHA" "$GOVERNANCE_LEVEL" <<'PYTHON'
          import re
          import subprocess
          import sys

          base, head, governance_level = sys.argv[1:]
          if governance_level not in {"G0", "G1", "G2", "G3", "G4"}:
              raise SystemExit("GOVERNANCE_LEVEL must match the value declared in the local overlay.")

          def changed(*options):
              output = subprocess.check_output(
                  ["git", "diff", "--name-only", "-z", *options, base, head, "--"])
              return output.split(b"\0")[:-1]

          # Include both sides of moves when deciding whether governance was touched.
          prefixes = (b"constitution/", b"ci/", b"architecture/", b"interface/", b"adr/")
          if not any(path.startswith(prefixes) for path in changed("--no-renames")):
              print("SKIP: no governance-impacting paths changed")
              sys.exit(0)

          # A deletion, detected rename, template, symlink or type change is not a decision update.
          for path in changed("--find-renames=50%", "--diff-filter=AM"):
              if not re.fullmatch(rb"adr/ADR_[0-9]+_[^/]+\.md", path):
                  continue
              entry = subprocess.check_output(["git", "ls-tree", "-z", head, "--", path])
              metadata = entry.split(b"\t", 1)[0].split()
              if len(metadata) == 3 and metadata[:2] in ([b"100644", b"blob"], [b"100755", b"blob"]):
                  print("PASS: added/modified numbered ADR exists at HEAD; content still needs review")
                  sys.exit(0)
          if governance_level == "G4":
              raise SystemExit("G4 requires an added or modified numbered ADR for governance-impacting paths.")
          if governance_level == "G3":
              print("::warning::A3 recommends an ADR at G3; this warning does not block the merge.")
          else:
              print(f"SKIP: A3 does not require a formal ADR at {governance_level}.")
          PYTHON
```

Governance prefixes match the kit workflow: `constitution/`, `ci/`, `architecture/`, `interface/`, `adr/`. Usage-only edits do not trigger this check's ADR requirement. An eligible record is an added or modified numbered `adr/ADR_<number>_<name>.md` regular file present at the tested revision. Deletions, templates, symlinks, type changes and Git-detected renames do not qualify. A move alone records no new decision; add/update a decision separately. Git's similarity classification is a heuristic, so substantial rewrites/moves and the decision's meaning still require review. The check does not validate ADR content or prove approval.

## 5) AEP declaration validation

Applicability is based on risk, dependent non-trivial steps, handoff, and concurrency (`usage/AEP_VALIDATION.md`). File count is only an advisory prompt to review applicability. Missing declarations warn; an explicitly declared plan must satisfy the structured format, even in a one-file PR.

Merge the upstream `.github/workflows/aep-advisory.yml` into a host-owned workflow and point its validator/test paths to the declared kit root (for example `vendor/AI_governance/ci/validate_aep.py`). Use the workflow and validator from the **same pinned kit revision**. Copy `ci/tests/` as well if retaining the reference workflow's regression-test step. The standard bundle includes `ci/`; minimal adopters can read/copy these files from the upstream kit. No external Python packages are needed.

The reference workflow runs on documentation-only PRs too, because canonical governance and agent-policy Markdown can be HIGH-risk, and reruns when the PR is edited. Missing declarations remain advisory.

The validation step is:

```yaml
- name: Validate AEP declaration
  env:
    PR_BODY: ${{ github.event.pull_request.body }}
    CHANGED_FILES: ${{ steps.diff.outputs.count }}
  run: python3 ci/validate_aep.py --changed-files "$CHANGED_FILES"
```

Use a read-only `contents` token and non-persistent checkout credentials, as in the reference workflow. Keep PR text in an environment variable; do not interpolate it into shell source or execute commands from the declaration. The reference workflow runs on pull_request events, not privileged pull_request_target.

The checker validates declared data, not authority, feasibility, completion, or correctness. Review those separately. Migrate legacy `AEP Status` plans using the structured example in `usage/AEP_VALIDATION.md`; the old whole-body grep is no longer the reference.

## 6) Governance waiver label advisory

When a PR uses label `governance-waiver`, require the waiver block in the PR body (`usage/GOVERNANCE_WAIVERS.md`). The heading must contain a non-placeholder value for each required field, including the PR/issue link, and Expiration must be a current or future ISO date (inclusive through the stated date). Field names mentioned outside that section do not count. The check warns and still exits 0; the reference job reruns when the PR is edited. Kit repo reference: `.github/workflows/governance-waiver-advisory.yml`.

```yaml
name: governance-waiver-advisory
on:
  pull_request:
    types: [opened, synchronize, reopened, labeled, edited]
jobs:
  waiver:
    if: contains(github.event.pull_request.labels.*.name, 'governance-waiver')
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Require waiver block in PR body
        env:
          PR_BODY: ${{ github.event.pull_request.body }}
        run: |
          set -euo pipefail
          python3 - "$PR_BODY" <<'PY'
          import re
          import sys
          from datetime import date
          body = sys.argv[1]
          placeholders = {"yes/no", "tbd", "todo", "n/a", "na", "none", "later", "...", "-", "yyyy-mm-dd"}
          required = (
              ("gate id", "Gate ID"),
              ("owner", "Owner"),
              ("expiration", "Expiration"),
              ("compensating control", "Compensating control"),
              ("pr/issue", "PR/issue"),
          )
          def heading(line):
              match = re.match(r"^(#{1,6})\s+(.*?)\s*$", line)
              return (len(match.group(1)), match.group(2)) if match else None
          def section(pattern):
              lines = body.splitlines()
              start = level = None
              for index, line in enumerate(lines):
                  found = heading(line)
                  if found and re.fullmatch(pattern, found[1], re.IGNORECASE):
                      start, level = index + 1, found[0]
                      break
              if start is None:
                  return None
              end = len(lines)
              for index in range(start, len(lines)):
                  found = heading(lines[index])
                  if found and found[0] <= level:
                      end = index
                      break
              return lines[start:end]
          def meaningful(raw):
              return "" if raw.casefold().rstrip(".") in placeholders else raw
          lines = section(r"Governance waiver(?:\s+\([^)]*\))?")
          if lines is None:
              print("::warning::PR has governance-waiver label but no Governance waiver section (see usage/GOVERNANCE_WAIVERS.md)")
              raise SystemExit(0)
          found = {}
          for line in lines:
              text = re.sub(r"^\s*[-*]\s*", "", line).strip().replace("**", "")
              if ":" not in text:
                  continue
              label, raw = text.split(":", 1)
              found[label.strip().casefold()] = raw.strip()
          for key, label in required:
              raw = found.get(key, "")
              if key == "expiration":
                  try:
                      expiration = date.fromisoformat(raw)
                      ok = expiration >= date.today()
                      if not ok:
                          print(f"::warning::Waiver expiration has passed: {raw}")
                          continue
                  except ValueError:
                      ok = False
              else:
                  ok = bool(meaningful(raw))
              if not ok:
                  print(f"::warning::Waiver block missing value: {label}")
          PY
```

## 7) DOC DELTA check (advisory by default)

By default, warn when non-documentation paths change without a populated `DOC DELTA` section in the PR body. A mention outside the section, an empty heading, or a template whose values are blank or placeholders does not count. Set `DOC_DELTA_MODE: required` when the local overlay makes CI enforcement mandatory; this makes missing evidence fail the job. Keep the workflow setting aligned with the overlay—declaring policy in the overlay alone does not change CI behavior. Invalid mode values fail closed. Workflow and governance implementation changes are in scope; only Markdown and the documented `docs/`, `usage/`, and `adr/` paths are exempt. Kit repo: `.github/workflows/doc-delta-advisory.yml`.

```yaml
name: doc-delta-advisory
on:
  pull_request:
    types: [opened, synchronize, reopened, edited]
jobs:
  doc-delta:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - name: Warn when code paths change without DOC DELTA
        env:
          PR_BODY: ${{ github.event.pull_request.body }}
          BASE_SHA: ${{ github.event.pull_request.base.sha }}
          HEAD_SHA: ${{ github.sha }}
          DOC_DELTA_MODE: advisory
        run: |
          set -euo pipefail
          DOC_DELTA_MODE="${DOC_DELTA_MODE-advisory}"
          case "$DOC_DELTA_MODE" in
            advisory|required) ;;
            *) echo "::error::DOC_DELTA_MODE must be 'advisory' or 'required'."; exit 2 ;;
          esac
          BASE="$BASE_SHA"
          HEAD="$HEAD_SHA"
          CHANGED="$(git diff --name-only "$BASE" "$HEAD")"
          NON_DOC="$(echo "$CHANGED" | grep -Ev '^(.*\.md$|docs/|usage/|adr/)' || true)"
          if [ -z "$NON_DOC" ]; then exit 0; fi
          if python3 - "$PR_BODY" <<'PY'
          import re
          import sys
          body = sys.argv[1]
          placeholders = {"yes/no", "tbd", "todo", "n/a", "na", "none", "later", "...", "-", "yyyy-mm-dd"}
          def heading(line):
              match = re.match(r"^(#{1,6})\s+(.*?)\s*$", line)
              return (len(match.group(1)), match.group(2)) if match else None
          def section(pattern):
              lines = body.splitlines()
              start = level = None
              for index, line in enumerate(lines):
                  found = heading(line)
                  if found and re.fullmatch(pattern, found[1], re.IGNORECASE):
                      start, level = index + 1, found[0]
                      break
              if start is None:
                  return None
              end = len(lines)
              for index in range(start, len(lines)):
                  found = heading(lines[index])
                  if found and found[0] <= level:
                      end = index
                      break
              return lines[start:end]
          def value(line):
              text = re.sub(r"^\s*[-*]\s*", "", line).strip().replace("**", "")
              if not text:
                  return ""
              if ":" in text:
                  content = text.split(":", 1)[1].strip()
              elif text.endswith("?"):
                  return ""
              else:
                  content = text
              if content.casefold().rstrip(".") in placeholders:
                  return ""
              return content
          lines = section(r"DOC DELTA")
          raise SystemExit(0 if lines and any(value(line) for line in lines) else 1)
          PY
          then
            echo "DOC DELTA present."
            exit 0
          fi
          if [ "$DOC_DELTA_MODE" = "required" ]; then
            echo "::error::Non-doc paths changed without a populated DOC DELTA section; required by DOC_DELTA_MODE."
            exit 1
          fi
          echo "::warning::Non-doc paths changed without a populated DOC DELTA section (ci/DOC_GATES.md D2)"
```

## Notes for adopters

- Keep this file as a **starter pack**; adapt commands to your stack.
- Prefer **inline CI `run:` steps** and existing CI actions over custom repository scripts (`adr/ADR_0004_Tooling_Is_Experimental.md`).
- Keep rule text canonical in:
  - `ci/DOC_GATES.md`
  - `ci/TEST_GATES.md`
  - `ci/ARCHITECTURE_GATES.md`
  - `constitution/AI_ENFORCEMENT.md`

## Related Documents

- `.github/workflows/doc-hygiene.yml` (kit repo reference)
- `.github/workflows/aep-advisory.yml` (kit repo reference)
- `.github/workflows/adr-required.yml` (kit repo reference)
- `usage/CI_MINIMUM_ADOPTION.md`
- `usage/GOVERNANCE_WAIVERS.md`
- `usage/BOUNDARY_GATE_RECIPES.md`
- `.github/workflows/doc-delta-advisory.yml`
- `.github/workflows/governance-waiver-advisory.yml`
- `usage/AEP_VALIDATION.md`
- `ci/DOC_GATES.md`
- `ci/TEST_GATES.md`
- `ci/ARCHITECTURE_GATES.md`
- `constitution/AI_ENFORCEMENT.md`
