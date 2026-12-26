"""Execute published doc-hygiene steps against planted failures.

Provenance: AI_governance kit (https://github.com/rhemzal/AI_governance).
Python standard library, Bash and Git. Some steps use a stand-in yq path list.
Use pinned yq and offline lychee for the real guides and selected copies.
Offline lychee does not resolve remote URLs.
"""

import fnmatch
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys
import tarfile
import tempfile
import textwrap
import urllib.request
import unittest


ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = (ROOT / ".github/workflows/doc-hygiene.yml").read_text()
PR_TEMPLATE = (ROOT / ".github/pull_request_template.md").read_text()


def named_run(yaml_text, step_name):
    marker = f"- name: {step_name}\n"
    start = yaml_text.find(marker)
    if start < 0:
        raise AssertionError(f"missing step: {step_name}")
    match = re.search(r"^( +)run: \|\n", yaml_text[start:], re.MULTILINE)
    if not match:
        raise AssertionError(f"missing run block: {step_name}")
    lines = []
    block = yaml_text[start + match.end():]
    indent = len(match.group(1))
    for line in block.splitlines():
        if line.strip() and len(line) - len(line.lstrip(" ")) <= indent:
            break
        lines.append(line)
    return textwrap.dedent("\n".join(lines)).rstrip() + "\n"


ROOT_META = named_run(WORKFLOW, "Required root meta files exist")
PROVENANCE = named_run(WORKFLOW, "Provenance banners on import targets")
ANTI_FRAGMENTATION = named_run(WORKFLOW, "Anti-fragmentation (D5, PR only)")
CROSS_REF = named_run(WORKFLOW, "Bundled cross-refs (checklist item 3)")
MANIFEST_PATHS = named_run(WORKFLOW, "Manifest explicit paths exist")
COUPLING = named_run(WORKFLOW, "Constitution edits touch the claim-card registry")
ROOT_FILES = ("README.md", "kit-manifest.yml", "VERSIONING.md", "DEVELOPMENT.md", "CHANGELOG.md")


def d5_review(paths, overlap="none identified", consolidation="no merge required; topics are distinct"):
    return (
        "### D5 New documentation review\n"
        f"- New docs: {', '.join(paths)}\n"
        f"- Overlap review: {overlap}\n"
        f"- Consolidation decision: {consolidation}\n"
    )


def pinned_yq():
    """Return the yq release named in doc-hygiene, cached outside the repo."""
    match = re.search(
        r"https://github.com/mikefarah/yq/releases/download/(v\d+\.\d+\.\d+)/yq_linux_amd64",
        WORKFLOW,
    )
    if not match:
        raise AssertionError("doc-hygiene no longer names a pinned linux yq release")
    version, url = match.group(1), match.group(0)
    bindir = Path("/tmp") / f"ai-governance-yq-{version}"
    binary = bindir / "yq"
    if not binary.is_file():
        bindir.mkdir(parents=True, exist_ok=True)
        request = urllib.request.Request(url, headers={"User-Agent": "ai-governance-gate-test"})
        with urllib.request.urlopen(request, timeout=30) as response:
            binary.write_bytes(response.read())
        binary.chmod(0o755)
    env = os.environ.copy()
    env["PATH"] = str(bindir) + os.pathsep + "/usr/bin:/bin"
    return binary, env, version


def pinned_lychee():
    """Return the lychee release and hub arguments named in doc-hygiene."""
    match = re.search(r"lycheeVersion:\s*(v\d+\.\d+\.\d+)\s*\n\s*args:\s*(.+)", WORKFLOW)
    if not match:
        raise AssertionError("doc-hygiene no longer names a lychee version and args")
    version, tokens = match.group(1), shlex.split(match.group(2).strip())
    flags = [token for token in tokens if token.startswith("-")]
    hubs = [token for token in tokens if not token.startswith("-")]
    bindir = Path("/tmp") / f"ai-governance-lychee-{version}"
    binary = bindir / "lychee"
    if not binary.is_file():
        bindir.mkdir(parents=True, exist_ok=True)
        archive = bindir / "lychee.tar.gz"
        if not archive.is_file():
            url = (
                "https://github.com/lycheeverse/lychee/releases/download/"
                f"lychee-{version}/lychee-x86_64-unknown-linux-gnu.tar.gz"
            )
            request = urllib.request.Request(url, headers={"User-Agent": "ai-governance-gate-test"})
            with urllib.request.urlopen(request, timeout=60) as response:
                archive.write_bytes(response.read())
        with tarfile.open(archive) as tar:
            member = next(
                item for item in tar.getmembers()
                if Path(item.name).name == "lychee" and item.isfile()
            )
            extracted = tar.extractfile(member)
            binary.write_bytes(extracted.read())
        binary.chmod(0o755)
    return binary, flags, hubs, version


def shell(script, cwd, env=None):
    return subprocess.run(["bash", "-c", script], cwd=cwd, capture_output=True,
                          text=True, timeout=15, env=env)


class DocHygieneBlocks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "repo"
        self.root.mkdir()

    def write(self, path, text):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text)

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True,
                                       stderr=subprocess.STDOUT, timeout=10).strip()

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "Fixture change")
        return self.git("rev-parse", "HEAD")

    def test_passing_hygiene_does_not_close_findings(self):
        findings = "A-08 remains open.\n"
        self.write("usage/FIX_PLAN.md", findings)
        for name in ROOT_FILES:
            self.write(name, "present\n")
        result = shell(ROOT_META, self.root)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(findings, (self.root / "usage/FIX_PLAN.md").read_text(encoding="utf-8"))
        self.assertNotIn("closed", result.stdout.casefold())
        self.assertNotIn("FIX_PLAN", WORKFLOW)

    def test_missing_root_meta_file_fails_and_the_set_passes(self):
        missing = shell(ROOT_META, self.root)
        self.assertNotEqual(missing.returncode, 0, missing.stdout + missing.stderr)
        self.assertIn("Missing required file: README.md", missing.stdout + missing.stderr)
        for name in ROOT_FILES:
            self.write(name, "present\n")
        present = shell(ROOT_META, self.root)
        self.assertEqual(present.returncode, 0, present.stdout + present.stderr)

    def test_missing_provenance_banner_fails(self):
        self.write("constitution/NOTE.md", "No banner here.\n")
        late = "x" * 500 + "\nProvenance: too late\n"
        self.write("usage/LATE.md", late)
        result = shell(PROVENANCE, self.root)
        message = result.stdout + result.stderr
        self.assertNotEqual(result.returncode, 0, message)
        self.assertIn("Missing Provenance banner: constitution/NOTE.md", message)
        self.assertIn("Missing Provenance banner: usage/LATE.md", message)

    def test_provenance_banner_in_the_header_passes(self):
        self.write("constitution/NOTE.md", "Provenance: kit\n\nBody.\n")
        self.write("AGENTS.md", "Provenance: kit\n")
        result = shell(PROVENANCE, self.root)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_d5_requires_a_markdown_link_from_an_index(self):
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Gate fixture")
        self.git("config", "user.email", "gate-fixture@example.invalid")
        self.write("README.md", "See AGENT_EVALUATION.md.\n")
        self.write("architecture/README.md", "hub\n")
        self.write("usage/DEBUGGING_INDEX.md", "hub\n")
        base = self.commit()
        self.write("usage/UNLINKED_DOC.md", "new\n")
        head = self.commit()
        env = os.environ.copy()
        env.update(BASE_SHA=base, HEAD_SHA=head, PR_BODY=d5_review(["usage/UNLINKED_DOC.md"]))
        failed = shell(ANTI_FRAGMENTATION, self.root, env)
        message = failed.stdout + failed.stderr
        self.assertNotEqual(failed.returncode, 0, message)
        self.assertIn("usage/UNLINKED_DOC.md", message)
        self.git("rm", "-q", "usage/UNLINKED_DOC.md")
        self.write("usage/AGENT_EVALUATION.md", "linked by basename\n")
        head = self.commit()
        env["HEAD_SHA"] = head
        env["PR_BODY"] = d5_review(["usage/AGENT_EVALUATION.md"])
        bare_mention = shell(ANTI_FRAGMENTATION, self.root, env)
        self.assertNotEqual(bare_mention.returncode, 0, bare_mention.stdout + bare_mention.stderr)
        self.assertIn("not linked", (bare_mention.stdout + bare_mention.stderr).casefold())
        self.write("README.md", "See [Agent evaluation](usage/AGENT_EVALUATION.md).\n")
        env["HEAD_SHA"] = self.commit()
        linked = shell(ANTI_FRAGMENTATION, self.root, env)
        self.assertEqual(linked.returncode, 0, linked.stdout + linked.stderr)

    def test_d5_scans_new_docs_across_repository_owned_directories(self):
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Gate fixture")
        self.git("config", "user.email", "gate-fixture@example.invalid")
        paths = (
            "NEW_ROOT_GUIDE.md",
            ".github/agent-guide.md",
            "adr/new-decision.md",
            "architecture/new-topic.md",
            "ci/new-policy.md",
            "constitution/new-rule.md",
            "governance/new-process.md",
            "interface/new-contract.md",
            "research/new-study.md",
            "usage/new-guide.md",
        )
        self.write("README.md", "Repository guide\n")
        base = self.commit()
        for path in paths:
            self.write(path, "New documentation.\n")
        head = self.commit()
        env = os.environ.copy()
        env.update(BASE_SHA=base, HEAD_SHA=head, PR_BODY=d5_review(paths))

        rejected = shell(ANTI_FRAGMENTATION, self.root, env)
        message = rejected.stdout + rejected.stderr
        self.assertNotEqual(rejected.returncode, 0, message)
        for path in paths:
            self.assertIn(path, message)

        self.write(
            "README.md",
            "\n".join(f"[{path}]({path})" for path in paths) + "\n",
        )
        env["HEAD_SHA"] = self.commit()
        accepted = shell(ANTI_FRAGMENTATION, self.root, env)
        self.assertEqual(accepted.returncode, 0, accepted.stdout + accepted.stderr)

    def test_d5_requires_each_new_path_as_an_exact_list_entry(self):
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Gate fixture")
        self.git("config", "user.email", "gate-fixture@example.invalid")
        path = "usage/guide.md"
        self.write("README.md", f"See [the new guide]({path}).\n")
        base = self.commit()
        self.write(path, "New guide.\n")
        head = self.commit()
        env = os.environ.copy()
        env.update(BASE_SHA=base, HEAD_SHA=head)

        for near_match in (
            "usage/guide.md-extra",
            "prefix/usage/guide.md",
            "usage/other.md",
        ):
            with self.subTest(near_match=near_match):
                env["PR_BODY"] = d5_review([near_match])
                rejected = shell(ANTI_FRAGMENTATION, self.root, env)
                message = rejected.stdout + rejected.stderr
                self.assertNotEqual(rejected.returncode, 0, message)
                self.assertIn(f"does not list exact new documentation path: {path}", message)

        env["PR_BODY"] = d5_review([path])
        exact = shell(ANTI_FRAGMENTATION, self.root, env)
        self.assertEqual(exact.returncode, 0, exact.stdout + exact.stderr)

    def test_d5_accepts_an_exact_new_path_containing_spaces(self):
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Gate fixture")
        self.git("config", "user.email", "gate-fixture@example.invalid")
        path = "usage/user guide.md"
        self.write("README.md", f"See [the new guide](<{path}>).\n")
        base = self.commit()
        self.write(path, "New guide.\n")
        head = self.commit()
        env = os.environ.copy()
        env.update(
            BASE_SHA=base,
            HEAD_SHA=head,
            PR_BODY=d5_review([path]),
        )

        accepted = shell(ANTI_FRAGMENTATION, self.root, env)
        self.assertEqual(accepted.returncode, 0, accepted.stdout + accepted.stderr)

    def test_d5_runs_when_the_pull_request_body_is_edited(self):
        trigger = WORKFLOW.split("  workflow_dispatch:", 1)[0].split("  pull_request:", 1)[1]
        match = re.search(r"(?m)^\s+types:\s*\[([^\]]+)\]", trigger)
        self.assertIsNotNone(match, "doc-hygiene must declare pull_request activity types")
        event_types = {event.strip() for event in match.group(1).split(",")}
        self.assertTrue({"opened", "synchronize", "reopened", "edited"} <= event_types)

    def test_doc_hygiene_uses_read_only_permissions_and_does_not_persist_checkout_credentials(self):
        self.assertRegex(WORKFLOW, r"(?m)^permissions:\n  contents: read$")
        self.assertRegex(
            WORKFLOW,
            r"(?ms)- uses: actions/checkout@v4\n\s+with:\n\s+fetch-depth: 0\n\s+persist-credentials: false",
        )
        self.assertNotRegex(WORKFLOW, r"(?mi)^\s+(?:actions|checks|contents|pull-requests):\s+write$")

    def test_d5_requires_overlap_review_and_consolidation_evidence(self):
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Gate fixture")
        self.git("config", "user.email", "gate-fixture@example.invalid")
        self.write("README.md", "See [the new guide](new-guide.md).\n")
        base = self.commit()
        self.write("new-guide.md", "A new topic.\n")
        head = self.commit()
        env = os.environ.copy()
        env.update(
            BASE_SHA=base,
            HEAD_SHA=head,
            PR_BODY=d5_review(
                ["new-guide.md"],
                overlap="usage/EXISTING.md covers a related topic",
                consolidation="TODO",
            ),
        )
        rejected = shell(ANTI_FRAGMENTATION, self.root, env)
        self.assertNotEqual(rejected.returncode, 0, rejected.stdout + rejected.stderr)
        self.assertIn("consolidation", (rejected.stdout + rejected.stderr).casefold())

        env["PR_BODY"] = d5_review(
            ["new-guide.md"],
            overlap="usage/EXISTING.md covers a related topic",
            consolidation="Keep separate because this guide serves a different audience.",
        )
        accepted = shell(ANTI_FRAGMENTATION, self.root, env)
        self.assertEqual(accepted.returncode, 0, accepted.stdout + accepted.stderr)

    def test_d5_follows_only_reachable_navigation_hubs(self):
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Gate fixture")
        self.git("config", "user.email", "gate-fixture@example.invalid")
        self.write("README.md", "See CONTRIBUTING.md.\n")
        base = self.commit()
        docs = ["CONTRIBUTING.md", "research/README.md", "research/STUDY.md"]
        self.write(docs[0], "[Studies](research/README.md)\n")
        self.write(docs[1], "[Back](../CONTRIBUTING.md) [Study](./STUDY.md#scope)\n")
        self.write(docs[2], "## Scope\n")
        env = dict(os.environ, BASE_SHA=base, HEAD_SHA=self.commit(), PR_BODY=d5_review(docs))
        orphan = shell(ANTI_FRAGMENTATION, self.root, env)
        self.assertNotEqual(orphan.returncode, 0)
        for doc in docs:
            self.assertIn(doc, orphan.stderr)
        self.write("README.md", "[Contribute](CONTRIBUTING.md)\n")
        env["HEAD_SHA"] = self.commit()
        linked = shell(ANTI_FRAGMENTATION, self.root, env)
        self.assertEqual(linked.returncode, 0, linked.stdout + linked.stderr)

    def test_d5_accepts_the_adr_index_as_a_known_navigation_hub(self):
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Gate fixture")
        self.git("config", "user.email", "gate-fixture@example.invalid")
        self.write("README.md", "See the [ADR index](adr/README.md).\n")
        self.write("adr/README.md", "# Accepted decisions\n")
        base = self.commit()
        path = "adr/ADR_0021_Gate_Failure_Semantics.md"
        self.write(path, "Decision record.\n")
        self.write(
            "adr/README.md",
            "# Accepted decisions\n\n- [ADR 0021](ADR_0021_Gate_Failure_Semantics.md)\n",
        )
        head = self.commit()
        env = os.environ.copy()
        env.update(BASE_SHA=base, HEAD_SHA=head, PR_BODY=d5_review([path]))

        result = shell(ANTI_FRAGMENTATION, self.root, env)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_acceptance_runner_and_import_sources_trigger_doc_hygiene(self):
        trigger = WORKFLOW.split("  workflow_dispatch:", 1)[0].split("  pull_request:", 1)[1]
        patterns = re.findall(r'(?m)^      - "([^"]+)"$', trigger)
        for path in ("ci/run_task_acceptance_check.sh", "ci/uncommitted_diff_identity.py",
                     "ci/bundle_neutrality_denylist.txt", "LICENSE", "LICENSE-CODE",
                     "research/experiments/example/trace.jsonl", "architecture/rag/data.txt"):
            with self.subTest(path=path):
                self.assertTrue(any(fnmatch.fnmatchcase(path, p) for p in patterns))

    def test_pull_request_template_exposes_machine_checked_d5_evidence_fields(self):
        self.assertIn("### D5 New documentation review", PR_TEMPLATE)
        section = PR_TEMPLATE.split("### D5 New documentation review", 1)[1]
        for field in ("New docs", "Overlap review", "Consolidation decision"):
            with self.subTest(field=field):
                self.assertRegex(section, rf"(?im)^\s*-\s*{re.escape(field)}\s*:")

    def yq_env(self, paths, fail=False):
        bindir = Path(self.temp.name) / "bin"
        bindir.mkdir(exist_ok=True)
        script = bindir / "yq"
        if fail:
            body = "#!/bin/sh\nexit 2\n"
        else:
            body = "#!/bin/sh\n" + "".join(f"printf '%s\\n' '{path}'\n" for path in paths)
        script.write_text(body)
        script.chmod(0o755)
        env = os.environ.copy()
        env["PATH"] = str(bindir) + os.pathsep + "/usr/bin:/bin"
        return env

    def test_usage_link_outside_the_bundle_fails(self):
        self.write("usage/QUICKGUIDE.md", "See [other](../OUTSIDE.md).\n")
        self.write("OUTSIDE.md", "exists\n")
        result = shell(CROSS_REF, self.root, self.yq_env(["usage/"]))
        message = result.stdout + result.stderr
        self.assertNotEqual(result.returncode, 0, message)
        self.assertIn("Bundled cross-ref FAIL (minimal): usage/QUICKGUIDE.md references OUTSIDE.md", message)

    def test_usage_link_inside_a_bundle_directory_passes(self):
        self.write("usage/QUICKGUIDE.md", "See [plan](AEP_VALIDATION.md).\n")
        self.write("usage/AEP_VALIDATION.md", "No further links.\n")
        result = shell(CROSS_REF, self.root, self.yq_env(["usage/"]))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_allowlisted_root_link_passes_and_other_root_names_fail(self):
        self.write("usage/QUICKGUIDE.md", "See [hub](../README.md) and `CHANGELOG.md`.\n")
        self.write("README.md", "hub\n")
        self.write("CHANGELOG.md", "log\n")
        result = shell(CROSS_REF, self.root, self.yq_env(["usage/"]))
        message = result.stdout + result.stderr
        self.assertNotEqual(result.returncode, 0, message)
        self.assertIn("references CHANGELOG.md", message)
        self.assertNotIn("references README.md", message)

    def test_missing_manifest_directory_fails(self):
        self.write("usage/keep.md", "ok\n")
        result = shell(MANIFEST_PATHS, self.root, self.yq_env(["usage/", "missing-dir/"]))
        message = result.stdout + result.stderr
        self.assertNotEqual(result.returncode, 0, message)
        self.assertIn("Missing directory (minimal): missing-dir/", message)

    def test_missing_manifest_file_fails_and_present_paths_pass(self):
        missing = shell(MANIFEST_PATHS, self.root, self.yq_env(["absent.yml"]))
        message = missing.stdout + missing.stderr
        self.assertNotEqual(missing.returncode, 0, message)
        self.assertIn("Missing path (minimal): absent.yml", message)
        self.write("usage/keep.md", "ok\n")
        self.write("README.md", "hub\n")
        present = shell(MANIFEST_PATHS, self.root, self.yq_env(["usage/", "README.md"]))
        self.assertEqual(present.returncode, 0, present.stdout + present.stderr)

    def test_manifest_paths_fail_closed_when_yq_fails(self):
        result = shell(MANIFEST_PATHS, self.root, self.yq_env([], fail=True))
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_real_yq_reads_the_manifest_and_rejects_a_planted_gap(self):
        binary, env, version = pinned_yq()
        identity = subprocess.run([str(binary), "--version"], capture_output=True, text=True, timeout=15)
        self.assertEqual(identity.returncode, 0, identity.stderr)
        self.assertIn(version, identity.stdout + identity.stderr)
        present = shell(MANIFEST_PATHS, ROOT, env)
        self.assertEqual(present.returncode, 0, present.stdout + present.stderr)
        linked = shell(CROSS_REF, ROOT, env)
        self.assertEqual(linked.returncode, 0, linked.stdout + linked.stderr)
        self.write("kit-manifest.yml", (ROOT / "kit-manifest.yml").read_text())
        self.write("usage/QUICKGUIDE.md", "See [other](../NOT_IN_BUNDLE.md).\n")
        self.write("NOT_IN_BUNDLE.md", "exists\n")
        rejected = shell(MANIFEST_PATHS, self.root, env)
        message = rejected.stdout + rejected.stderr
        listed = subprocess.run(
            [str(binary), "-r", ".bundles.minimal.paths[]", str(self.root / "kit-manifest.yml")],
            capture_output=True, text=True, timeout=15, check=False,
        )
        self.assertEqual(listed.returncode, 0, listed.stderr)
        missing = next(
            path for path in listed.stdout.splitlines()
            if path and not (self.root / path.rstrip("/")).exists()
        )
        kind = "directory" if missing.endswith("/") else "path"
        self.assertNotEqual(rejected.returncode, 0, message)
        self.assertIn(f"Missing {kind} (minimal): {missing}", message)
        outside = shell(CROSS_REF, self.root, env)
        outside_message = outside.stdout + outside.stderr
        self.assertNotEqual(outside.returncode, 0, outside_message)
        self.assertIn("references NOT_IN_BUNDLE.md", outside_message)

    def test_lychee_rejects_a_missing_local_hub_link(self):
        binary, flags, hubs, version = pinned_lychee()
        identity = subprocess.run([str(binary), "--version"], capture_output=True, text=True, timeout=15)
        self.assertEqual(identity.returncode, 0, identity.stderr)
        self.assertIn(version.lstrip("v"), identity.stdout + identity.stderr)
        self.write("README.md", "See [gone](./missing.md) and <mailto:a@example.invalid>.\n")
        broken = subprocess.run(
            [str(binary), *flags, "--offline", "./README.md"],
            cwd=self.root, capture_output=True, text=True, timeout=30,
        )
        message = broken.stdout + broken.stderr
        self.assertNotEqual(broken.returncode, 0, message)
        self.assertIn("File not found", message)
        self.assertNotIn("mailto:", message)
        self.write("present.md", "here\n")
        self.write("README.md", "See [here](./present.md).\n")
        good = subprocess.run(
            [str(binary), *flags, "--offline", "./README.md"],
            cwd=self.root, capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(good.returncode, 0, good.stdout + good.stderr)
        # Simulate the repository About link without fetching the live default branch.
        readme = (ROOT / "README.md").as_uri()
        self.write("about.md", f"[About]({readme}#find-what-you-need-fast-navigation)\n")
        hubs_result = subprocess.run(
            [str(binary), *flags, "--offline", "--include-fragments=anchor-only",
             *hubs, str(self.root / "about.md")],
            cwd=ROOT, capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(hubs_result.returncode, 0, hubs_result.stdout + hubs_result.stderr)

    def test_copied_guides_have_local_link_targets(self):
        """Check the files the adopter actually receives, including exclusions."""
        yq, _, _ = pinned_yq()
        lychee, flags, _, _ = pinned_lychee()
        manifest = self.root / "manifest.json"
        manifest.write_bytes(subprocess.check_output(
            [str(yq), "-o=json", ".", "kit-manifest.yml"], cwd=ROOT, timeout=15,
        ))
        for selection in (("minimal",), ("standard",), ("minimal", "research"), ("full",)):
            with self.subTest(selection=selection):
                dest = self.root / "-".join(selection)
                args = [arg for name in selection for arg in ("--bundle", name)]
                subprocess.run(
                    [sys.executable, "ci/import_bundle.py", "--manifest-json", str(manifest),
                     "--source", ".", "--destination", str(dest), *args],
                    cwd=ROOT, check=True, capture_output=True, timeout=15,
                )
                pages = sorted(dest.glob("usage/*.md"))
                self.assertIn(dest / "usage/QUICKGUIDE.md", pages)
                if selection[0] != "minimal":
                    self.assertIn(dest / "usage/README.md", pages)
                    pages.append(dest / "ci/README.md")
                if "research" in selection or "full" in selection:
                    pages.append(dest / "research/README.md")
                checked = subprocess.run(
                    [str(lychee), *flags, "--offline", "--include-fragments=anchor-only",
                     *map(str, pages)],
                    cwd=dest, capture_output=True, text=True, timeout=30,
                )
                self.assertEqual(checked.returncode, 0, checked.stdout + checked.stderr)

    def test_copied_markdown_local_links_resolve(self):
        """Every local Markdown target in a delivered copy must exist in that copy."""
        yq, _, _ = pinned_yq()
        manifest = self.root / "manifest.json"
        manifest.write_bytes(subprocess.check_output(
            [str(yq), "-o=json", ".", "kit-manifest.yml"], cwd=ROOT, timeout=15,
        ))
        link = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
        fence = re.compile(r"```.*?```", re.S)
        selections = (
            ("minimal",),
            ("minimal", "architecture"),
            ("minimal", "research"),
            ("minimal", "architecture", "research"),
            ("standard",),
            ("standard", "architecture"),
            ("standard", "research"),
            ("standard", "architecture", "research"),
            ("full",),
        )
        for selection in selections:
            with self.subTest(selection=selection):
                dest = self.root / ("copy-" + "-".join(selection))
                args = [arg for name in selection for arg in ("--bundle", name)]
                subprocess.run(
                    [sys.executable, "ci/import_bundle.py", "--manifest-json", str(manifest),
                     "--source", ".", "--destination", str(dest), *args],
                    cwd=ROOT, check=True, capture_output=True, timeout=15,
                )
                missing = []
                for path in sorted(dest.rglob("*.md")):
                    relative = path.relative_to(dest).as_posix()
                    text = fence.sub("", path.read_text(encoding="utf-8"))
                    for match in link.finditer(text):
                        target = match.group(1).split("#", 1)[0]
                        if not target or target.startswith(("http://", "https://", "mailto:")):
                            continue
                        resolved = (path.parent / target).resolve()
                        try:
                            resolved.relative_to(dest.resolve())
                        except ValueError:
                            missing.append(f"{relative} -> {target}")
                            continue
                        if not resolved.exists():
                            missing.append(f"{relative} -> {target}")
                self.assertEqual(missing, [])

    def _coupling_repo(self):
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Gate fixture")
        self.git("config", "user.email", "gate-fixture@example.invalid")
        self.write("constitution/RULES.md", "Original rule\n")
        self.write("ci/claim_cards.json", "{\"schema_version\": 1}\n")
        self.write("README.md", "hub\n")
        return self.commit()

    def _coupling(self, base, head):
        env = os.environ.copy()
        env.update(BASE_SHA=base, HEAD_SHA=head)
        return shell(COUPLING, self.root, env)

    def test_constitution_edit_without_registry_fails(self):
        base = self._coupling_repo()
        self.write("constitution/RULES.md", "Changed thesis\n")
        head = self.commit()
        failed = self._coupling(base, head)
        message = failed.stdout + failed.stderr
        self.assertNotEqual(failed.returncode, 0, message)
        self.assertIn("without an added or modified ci/claim_cards.json", message)
        self.git("rm", "-q", "ci/claim_cards.json")
        deleted = self.commit()
        absent = self._coupling(base, deleted)
        absent_message = absent.stdout + absent.stderr
        self.assertNotEqual(absent.returncode, 0, absent_message)
        self.assertIn("absent at HEAD", absent_message)

    def test_constitution_edit_with_registry_passes(self):
        base = self._coupling_repo()
        self.write("constitution/RULES.md", "Changed thesis\n")
        self.write("ci/claim_cards.json", "{\"schema_version\": 1, \"cards\": []}\n")
        paired = self._coupling(base, self.commit())
        self.assertEqual(paired.returncode, 0, paired.stdout + paired.stderr)
        self.assertIn("coupling ok", paired.stdout)
        self.git("reset", "--hard", base)
        self.write("README.md", "unrelated\n")
        unrelated = self._coupling(base, self.commit())
        self.assertEqual(unrelated.returncode, 0, unrelated.stdout + unrelated.stderr)

    def test_cross_ref_fails_closed_without_yq(self):
        self.write("usage/QUICKGUIDE.md", "See [plan](AEP_VALIDATION.md).\n")
        self.write("usage/AEP_VALIDATION.md", "body\n")
        env = os.environ.copy()
        env["PATH"] = "/usr/bin:/bin"
        result = shell(CROSS_REF, self.root, env)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
