# AI governance for coding agents

**Give every coding agent the same definition of done.**

Your agent fixes the first failing test and says “done.” Half the issue is
still open. You start a new session and explain the project all over again.

AI_governance gives solo developers and teams a way to keep the rules in
the repository. Reusable instructions, review prompts and optional checks
help agents finish the whole request, show what they tested and hand off
what remains.

The Markdown core is **model-agnostic and project-agnostic**. Switch assistants
without rewriting your rules. Keep your language, framework, IDE and CI provider.

## Find what you need (fast navigation)

- **[Try it on a recent change](usage/QUICKGUIDE.md#try-it-on-a-recent-change)** — one read-only prompt, no installation.
- **[See what your project would gain](usage/QUICKGUIDE.md#recipe-e--adoption-assessment-existing-repo-kit-not-yet-imported--url-reference)** and what you can skip.
- **[Import the kit](usage/HOW_TO_IMPORT.md#option-a-copy-into-a-fresh-kit-directory)** or [update an existing copy](usage/HOW_TO_IMPORT.md#re-adoption).
- **[Contribute](CONTRIBUTING.md)** — run checks and review changes.

## A test passed. Did the fix work?

A video player should jump to the time you click. The test confirms the
click and exits successfully. **Which frame did the player display?**

In the [runnable example](usage/AI_RUN_EVIDENCE.md#did-the-player-show-the-right-frame),
the kit’s optional checker reports `PARTIAL` and names the missing check,
`seek.frame`. Now the reviewer knows what to ask for and the agent knows
what to test next.

## Choose how much to automate

| Tier | What changes for you |
| --- | --- |
| **A** | **Share rules.** Point agents to the same project instructions, test commands and handoff format. No plug-in needed. |
| **B** | **Guide the work.** Add Superpowers procedures for debugging, testing and review through a skill in your editor. |
| **C** | **Check the result.** Add experimental spec-gates and editor hooks to run your acceptance command and flag a failed check when the agent tries to stop. |

**Start with A.** Each tier builds on the last. B and C require explicit
approval and [setup in each editor](usage/ADOPTION_SCOPE_AND_HOSTS.md#three-adoption-tiers).
For Cursor or VS Code with GitHub Copilot, verify the integration in the
active profile. With other tools, stay on A. A Stop hook can flag a failed
check but cannot tell whether an entire plan is complete.

## How the rules guide a multi-step task

- **Before work**, the agent checks the requested outcomes, project decisions
  and which actions you authorized.
- **After each milestone**, the rules tell it to look for remaining work,
  investigate failures and continue within agreed limits.
- **At handoff**, ask for the revision, checks, results and unresolved items.
  A fresh session can pick up the next step. You decide whether to merge or deploy.

## Fit the process to the project

For a maintained solo project, start with **`standard` + G2 + CM0 + tier A**.
If you already have automated tests, use CM1. You can keep tier A.

- **[Bundle](usage/ADOPTION_BUNDLES.md#quick-picker)** — `minimal` for a trial, `standard` for everyday work. Add architecture or research guides as needed.
- **[Governance](constitution/ADAPTIVE_GOVERNANCE.md#4-governance-levels-g0g4)** — G0 exploration, G1 prototype, G2 maintained solo or multi-agent work, G3 shared releases, G4 high-stakes production.
- **[CI maturity](usage/CI_MINIMUM_ADOPTION.md#ci-maturity-levels-cm0cm3)** — CM0 documentation checks, CM1 repeatable tests, CM2 architecture boundaries, CM3 advisory risk signals and decision reviews.

Copy a [reviewed revision](VERSIONING.md#current-release-mapping) into a fresh
`vendor/AI_governance/` directory. Add a pointer to your existing instructions.
In a fresh session, ask the agent to find your project's test command.

## Explore the kit

[Daily work](usage/README.md) · [Core rules](constitution/AI_RULES.md) ·
[Agent instructions](AGENTS.md) · [CI checks](ci/README.md) ·
[Architecture](architecture/README.md) · [Decision records](adr/README.md) ·
[Versions and upgrades](VERSIONING.md)

## Reuse and support

Keep the provenance notices and include both licenses when copying the kit.
[CC BY 4.0](LICENSE) covers documentation and other non-code material.
[MIT](LICENSE-CODE) covers code.

This kit provides engineering guidance. It offers no legal advice or guarantee
of regulatory compliance. [Report a security issue](SECURITY.md).
