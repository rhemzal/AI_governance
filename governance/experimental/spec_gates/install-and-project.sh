#!/usr/bin/env bash
# shellcheck shell=bash
# One-time materialization of spec-gates runtime (pinned pilot versions).
# Run from kit repo root. Does not modify governance/experimental/spec_gates/policy.kit.json.
set -euo pipefail

SPEC_KIT_REV=76b80b5f439b7413978c2b28c752a09f92918b3e
SPEC_GATES_REV=1bf0894585f324852e92424d4aeab39a3f27b46b
SPEC_KIT_TAG=v1.5.1
SPEC_GATES_TAG=v0.7.1
SPEC_GATES_SHA256=7bc8d7576312c59eacdfcd70ce99f1f8435e523c57c3d73d70ca15d123d29b87
SPEC_GATES_VERSION="${SPEC_GATES_TAG#v}"
SPEC_GATES_ZIP="gates-${SPEC_GATES_VERSION}.zip"
SPEC_GATES_RELEASE_BASE="https://github.com/schwichtgit/spec-gates/releases/download/${SPEC_GATES_TAG}"

root="$(git rev-parse --show-toplevel)"
work="${TMPDIR:-/tmp}/ai-governance-spec-gates-install.XXXXXX"
work="$(mktemp -d "$work")"
trap 'rm -rf "$work"' EXIT

command -v uv >/dev/null 2>&1 || { echo "install: uv required" >&2; exit 1; }
command -v git >/dev/null 2>&1 || { echo "install: git required" >&2; exit 1; }
command -v curl >/dev/null 2>&1 || { echo "install: curl required" >&2; exit 1; }
command -v sha256sum >/dev/null 2>&1 || { echo "install: sha256sum required" >&2; exit 1; }
command -v cosign >/dev/null 2>&1 || { echo "install: cosign required" >&2; exit 1; }
command -v unzip >/dev/null 2>&1 || { echo "install: unzip required" >&2; exit 1; }
command -v jq >/dev/null 2>&1 || { echo "install: jq required" >&2; exit 1; }

timeout 90s git clone --depth 1 --branch "$SPEC_KIT_TAG" \
  https://github.com/github/spec-kit.git "$work/spec-kit"
test "$(git -C "$work/spec-kit" rev-parse HEAD)" = "$SPEC_KIT_REV"

timeout 90s git clone --depth 1 --branch "$SPEC_GATES_TAG" \
  https://github.com/schwichtgit/spec-gates.git "$work/spec-gates"
test "$(git -C "$work/spec-gates" rev-parse HEAD)" = "$SPEC_GATES_REV"

curl -fsSL -o "$work/$SPEC_GATES_ZIP" "$SPEC_GATES_RELEASE_BASE/$SPEC_GATES_ZIP"
curl -fsSL -o "$work/$SPEC_GATES_ZIP.sha256" "$SPEC_GATES_RELEASE_BASE/$SPEC_GATES_ZIP.sha256"
curl -fsSL -o "$work/$SPEC_GATES_ZIP.sigstore.json" \
  "$SPEC_GATES_RELEASE_BASE/$SPEC_GATES_ZIP.sigstore.json"
(
  cd "$work"
  grep -F "$SPEC_GATES_ZIP" "$SPEC_GATES_ZIP.sha256" | sha256sum -c -
)
archive_sha="$(sha256sum "$work/$SPEC_GATES_ZIP" | cut -d ' ' -f1)"
if [[ "$archive_sha" != "$SPEC_GATES_SHA256" ]]; then
  echo "install: release archive SHA-256 mismatch: $archive_sha" >&2
  exit 1
fi
cosign verify-blob --bundle "$work/$SPEC_GATES_ZIP.sigstore.json" \
  --certificate-identity-regexp \
  '^https://github.com/schwichtgit/spec-gates/.github/workflows/release.yml@' \
  --certificate-oidc-issuer https://token.actions.githubusercontent.com \
  "$work/$SPEC_GATES_ZIP"

uv venv --python 3.12 "$work/venv"
timeout 120s uv pip install --python "$work/venv/bin/python" \
  --constraint "$root/research/experiments/spec_kit_spec_gates/dependencies.txt" \
  "$work/spec-kit"

cd "$root"
timeout 120s "$work/venv/bin/specify" init --here --force --non-interactive \
  --integration cursor-agent --ignore-agent-tools

if "$work/venv/bin/specify" extension remove gates --keep-config --force >/dev/null 2>&1; then
  :
fi
printf 'y\n' | timeout 120s "$work/venv/bin/specify" extension add gates --force \
  --from "$SPEC_GATES_RELEASE_BASE/$SPEC_GATES_ZIP"

mkdir -p "$work/verified"
unzip -q "$work/$SPEC_GATES_ZIP" -d "$work/verified"
diff -r "$work/verified/gates" .specify/extensions/gates

installed_ver="$(sed -n 's/^  version: "\(.*\)"$/\1/p' .specify/extensions/gates/extension.yml | head -n 1)"
reg_ver="$(jq -r '.extensions.gates.version // empty' .specify/extensions/.registry 2>/dev/null || true)"
if [[ "$installed_ver" != "$SPEC_GATES_VERSION" || "$reg_ver" != "$SPEC_GATES_VERSION" ]]; then
  echo "install: extension/registry versions are ${installed_ver:-unknown}/${reg_ver:-unknown}; expected $SPEC_GATES_VERSION" >&2
  exit 1
fi

timeout 10s python3 "$root/governance/experimental/spec_gates/patch-copilot-commit-msg.py" \
  .specify/extensions/gates/runtime/hooks/git/commit-msg

mkdir -p .specify/gates
install -m 0644 "$root/governance/experimental/spec_gates/policy.kit.json" \
  .specify/gates/policy.json

timeout 120s bash .specify/extensions/gates/runtime/project.sh
bash governance/experimental/spec_gates/sync-policy.sh

echo "install: projected .specify/gates — review git status before commit"
