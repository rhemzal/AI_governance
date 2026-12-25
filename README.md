# AI governance for software projects

This kit gives developers and teams reusable instructions, decision templates
and continuous integration (CI) checks for reviewing changes made by AI coding agents.

## Find what you need (fast navigation)

### Evaluate the kit

[Copy the assessment prompt](usage/QUICKGUIDE.md#recipe-e--adoption-assessment-existing-repo-kit-not-yet-imported--url-reference)
into your project chat. Get a recommendation without changing files.

### Import into a project

[Copy and verify a snapshot](usage/HOW_TO_IMPORT.md#option-a-copy-into-a-fresh-kit-directory)
from a [reviewed revision](VERSIONING.md#current-release-mapping).
Already have a copy? [Update it safely](usage/HOW_TO_IMPORT.md#re-adoption).

### Maintain this kit

[Open the contributor guide](CONTRIBUTING.md) for local checks, review steps,
releases and work in progress.

## What to start with

For most projects, start with **`standard` + G2 + CM0 + tier A**.
This gives you the rules and guides, a review process for changes and a small
set of checks you can run by hand. For a short trial, choose `minimal`.

Use a fresh `vendor/AI_governance/` directory and merge a short pointer into
your existing agent instructions. Keep your own commands and project rules.
A successful copy verifies files. It cannot tell you whether your agent used them.

Extra procedures and IDE hooks need [separate setup and approval](usage/ADOPTION_SCOPE_AND_HOSTS.md).
You can use the kit without installing either.

## Try one change

Suppose an agent fixes a bug and says “tests passed.” What would a reviewer
need to know? In a fresh session, check whether the agent can find your
project’s test command and report which test reproduced the bug, what changed
after the fix and what remains unchecked.

## Where to go next

The rules live in `constitution/` and `ci/`. The guides below show how to use
them in your project.

- [Daily work](usage/README.md) — choose a prompt, diagnose a failure or review evidence.
- [Core rules](constitution/AI_RULES.md) — see what the project asks an agent to do.
- [Agent instructions](AGENTS.md) — connect your assistant to the kit.
- [CI checks](ci/README.md) — see what you can automate and what needs review.
- [Architecture](architecture/README.md) — compare designs for your project.
- [Decision records](adr/README.md) — document a choice or look up its rationale.
- [Versions and upgrades](VERSIONING.md) — choose a release and track updates.

## Reuse and support

Keep the provenance notices and include both licenses when copying the kit.
[CC BY 4.0](LICENSE) covers documentation and other non-code material.
[MIT](LICENSE-CODE) covers code.

This kit provides engineering guidance. It offers no legal advice or guarantee
of regulatory compliance. [Report a security issue](SECURITY.md).
