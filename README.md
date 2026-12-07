[![CI](https://github.com/paxtondowdy/pstack-codex/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/paxtondowdy/pstack-codex/actions/workflows/ci.yml)

<h1 align="center">Pstack Codex</h1>

<p align="center">
  <strong>Structured engineering for OpenAI Codex.</strong>
</p>

<p align="center">
  <a href="https://github.com/paxtondowdy/pstack-codex/releases">
    <img src="https://img.shields.io/github/v/release/paxtondowdy/pstack-codex?include_prereleases" alt="Release">
  </a>
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/python-3.9%2B-blue" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/status-alpha-orange" alt="Alpha">
</p>

An independent Codex-native port of [poteto's pstack](https://github.com/cursor/plugins/tree/main/pstack), originally created by Lauren Tan.

Pstack Codex brings structured engineering workflows, reusable skills, and custom agents to OpenAI Codex.

| Skills | Playbooks | Custom agents | Execution modes |
| :---: | :---: | :---: | :---: |
| 59 | 22 | 2 | 3 |

> **Early alpha:** This project is experimental. Review the [changelog](./CHANGELOG.md), [release audit](./docs/RELEASE-AUDIT.md), and [compatibility notes](./docs/COMPATIBILITY.md) before installing.

## Why Pstack Codex?

- Structured debugging and feature development.
- Root-cause analysis rather than superficial fixes.
- Evidence-based testing and verification.
- Configurable agent delegation and review.
- Safe, project-local installation and uninstallation.
- No mandatory third-party Python dependencies.

## Quick start

Clone the alpha release:

```sh
git clone --branch v0.1.0-alpha https://github.com/paxtondowdy/pstack-codex.git
cd pstack-codex
```

Review the installer scripts, then preview installation:

```sh
python3 scripts/install.py --project /absolute/path/to/project
```

Apply the reviewed installation:

```sh
python3 scripts/install.py --project /absolute/path/to/project --apply
```

Start a new Codex session in your target project and invoke:

```text
$setup-pstack
```

Then try:

```text
$poteto-mode investigate this bug, fix the root cause, and verify.
```

## Documentation

| Resource | Description |
| --- | --- |
| [User guide](./docs/guide/README.md) | Learn the engineering workflows |
| [Compatibility](./docs/COMPATIBILITY.md) | Supported and unsupported features |
| [Benchmarks](./docs/BENCHMARKS.md) | Experimental comparisons |
| [Testing](./docs/TESTING.md) | Validation and test coverage |
| [Release audit](./docs/RELEASE-AUDIT.md) | Release readiness and limitations |
| [Changelog](./CHANGELOG.md) | Version history |

## Install after review

Requires Python 3.9+ (standard library only) and a Codex host with native skill support. Installation safety is tested on macOS; Windows behavior is not verified. From a downloaded or cloned source distribution, review `scripts/install.py`, `scripts/ownership.py`, and `scripts/uninstall.py`, then preview a project-local installation:

```sh
python3 /path/to/pstack-codex/scripts/install.py --project /absolute/path/to/project --mode eco
```

Apply the reviewed plan by adding `--apply`. The default is a dry run. The installer script stays in the source distribution; it is not copied beside the installed README. `--mode eco|standard|max` sets the initial mode, defaulting to Eco, and preserves an existing mode configuration. No dependencies, global configuration, background services, or external integrations are installed. User-wide installation is a separate explicit option and must wait for your approval.

The installer copies skills into `<project>/.agents/skills`, reference material and
an ownership receipt into `.agents/pstack-codex`, and role definitions into
`.codex/agents`. It never edits `.codex/config.toml` or overwrites conflicting
files. Destination symlinks (including symlinked parent directories) are refused;
use the real absolute path. Start a new Codex session after applying. Keep the source distribution
for uninstallation. For a deliberately user-wide installation, substitute
`--user` for `--project ...`; the same dry-run and `--apply` rules apply.

## Uninstall safely

Preview first, then explicitly apply:

```sh
python3 /path/to/pstack-codex/scripts/uninstall.py --project /absolute/path/to/project
python3 /path/to/pstack-codex/scripts/uninstall.py --project /absolute/path/to/project --apply
```

For a user-wide install, use `--user` with the same source script. Uninstall
removes only receipt-owned regular files whose content hash and permissions
still match installation. It preserves user edits, pre-existing identical files,
unrelated files, symlinks, and all directories. Modified files keep their receipt
entries so they can be reviewed later. Missing or invalid receipts never trigger
bulk deletion; older installations require manual review. Do not delete the
receipt or use recursive removal on shared `.agents` or `.codex` directories.

See [setup](./docs/guide/01-setup.md) and [unsupported features](./docs/COMPATIBILITY.md).

## Use

In Codex, invoke `$setup-pstack`, then use `$poteto-mode` for work that benefits from the engineering playbooks:

```text
$poteto-mode users get duplicate notifications after retry. reproduce, fix the root cause, and verify.
```

Project `.codex/agents/` definitions register the two roles on supported hosts. Native Codex subagents receive the preserved [poteto-agent](./agents/poteto-agent.md) or [Comment Sicko](./agents/comment-sicko.md) role instructions. Workers inherit the parent model. Independent attempts and reviews remain useful, but this port does not claim cross-vendor diversity or private cloud isolation.

The [guide](./docs/guide/README.md) covers prompting, design, implementation, verification, sustained work, and adapting the skills. The [Benny pack](./automations/benny/README.md) retains manual triage and reproduction workflows; no scheduler or external posting is enabled.

## Execution modes

| Mode | Approach | Best suited for |
| --- | --- | --- |
| **Eco** | Usage-conscious workflow | Everyday development |
| **Standard** | Selective independent review | Complex features and bugs |
| **Max** | Full engineering workflow | Difficult investigations |

All modes retain required verification and permission boundaries.


Eco is the default and conserves usage. Standard adds selective independent scrutiny. Max runs the full original engineering workflow. All three preserve required tests, verification, and permission boundaries; they change the amount of process and review, not the evidence required to call work done. Delegate only when task complexity justifies it, including in Max.

Choose a mode for one task:

```text
$poteto-mode mode=max investigate this concurrency regression, reproduce it, then fix and verify.
```

The mode resolves in this order: explicit task choice, project `.agents/pstack-codex/execution.json`, user `~/.agents/pstack-codex/execution.json`, then Eco. Persist a project choice through `$setup-pstack` or edit its configuration:

```json
{"mode": "eco"}
```

Use `standard` or `max` for the other modes. A task override does not rewrite the saved default. User-wide configuration changes still require approval.

## Known limitations and evidence

- Skills are instructions, not enforcement or a background execution service.
  Host tools and permissions determine available behavior. Fresh-client skill
  discovery and custom-agent registration still need a release smoke check.
- Installation is additive, not an automatic upgrade or transaction. Conflicting
  files require reconciliation. A hard interruption can leave untracked files;
  uninstall conservatively preserves them. Do not run install/uninstall
  concurrently or while another process changes destination paths. Receipts are
  local ownership records, not signatures or protection from malicious edits.
- Bun, GitHub CLI, Java/TLC, Lean, and browser/video capabilities are optional
  external prerequisites for particular workflows; none is bundled or installed.
  The full upstream integration suite has not been run.
- No Cursor plugin manifest is needed for this port's installer. Cursor-specific
  services, scheduling, and cross-vendor execution are not supplied.
- The checked inventory benchmark tied baseline Codex on the shared tests.
  No speed, token-efficiency, or quality superiority is established. See
  [benchmark results and limits](./docs/BENCHMARKS.md) and [validation](./docs/TESTING.md).

## Playbooks

<details>
<summary>View all 22 playbooks</summary>

- [authoring a skill](./skills/poteto-mode/playbooks/authoring-a-skill.md)
- [autonomous run](./skills/poteto-mode/playbooks/autonomous-run.md)
- [autopilot full](./skills/poteto-mode/playbooks/autopilot-full.md)
- [autopilot stack](./skills/poteto-mode/playbooks/autopilot-stack.md)
- [babysit](./skills/poteto-mode/playbooks/babysit.md)
- [bug fix](./skills/poteto-mode/playbooks/bug-fix.md)
- [eval](./skills/poteto-mode/playbooks/eval.md)
- [feature](./skills/poteto-mode/playbooks/feature.md)
- [hillclimb](./skills/poteto-mode/playbooks/hillclimb.md)
- [investigation](./skills/poteto-mode/playbooks/investigation.md)
- [multi phase plan](./skills/poteto-mode/playbooks/multi-phase-plan.md)
- [opening a pr](./skills/poteto-mode/playbooks/opening-a-pr.md)
- [pause safely](./skills/poteto-mode/playbooks/pause-safely.md)
- [perf issue](./skills/poteto-mode/playbooks/perf-issue.md)
- [prototype](./skills/poteto-mode/playbooks/prototype.md)
- [refactoring](./skills/poteto-mode/playbooks/refactoring.md)
- [runtime forensics](./skills/poteto-mode/playbooks/runtime-forensics.md)
- [session pickup](./skills/poteto-mode/playbooks/session-pickup.md)
- [shipping](./skills/poteto-mode/playbooks/shipping.md)
- [trace forensics](./skills/poteto-mode/playbooks/trace-forensics.md)
- [visual parity](./skills/poteto-mode/playbooks/visual-parity.md)
- [worktree cleanup](./skills/poteto-mode/playbooks/worktree-cleanup.md)

</details>

## Skills

<details>
<summary>View all 59 skills</summary>

- [`$architect`](./skills/architect/SKILL.md)
- [`$arena`](./skills/arena/SKILL.md)
- [`$automate-me`](./skills/automate-me/SKILL.md)
- [`$benchmark-checklist`](./skills/benchmark-checklist/SKILL.md)
- [`$blast-radius`](./skills/blast-radius/SKILL.md)
- [`$bro`](./skills/bro/SKILL.md)
- [`$correct`](./skills/correct/SKILL.md)
- [`$create-formal-verification-skill`](./skills/create-formal-verification-skill/SKILL.md)
- [`$create-verification-skill`](./skills/create-verification-skill/SKILL.md)
- [`$figure-it-out`](./skills/figure-it-out/SKILL.md)
- [`$how`](./skills/how/SKILL.md)
- [`$in-your-own-words`](./skills/in-your-own-words/SKILL.md)
- [`$interrogate`](./skills/interrogate/SKILL.md)
- [`$ketchup`](./skills/ketchup/SKILL.md)
- [`$ketchup-video`](./skills/ketchup-video/SKILL.md)
- [`$maintain-formal-verification-skill`](./skills/maintain-formal-verification-skill/SKILL.md)
- [`$maintain-verification-skill`](./skills/maintain-verification-skill/SKILL.md)
- [`$make-bot-ui`](./skills/make-bot-ui/SKILL.md)
- [`$no-comments`](./skills/no-comments/SKILL.md)
- [`$poteto-help`](./skills/poteto-help/SKILL.md)
- [`$poteto-mode`](./skills/poteto-mode/SKILL.md)
- [`$principle-attack-the-premise`](./skills/principle-attack-the-premise/SKILL.md)
- [`$principle-boundary-discipline`](./skills/principle-boundary-discipline/SKILL.md)
- [`$principle-build-the-lever`](./skills/principle-build-the-lever/SKILL.md)
- [`$principle-encode-lessons-in-structure`](./skills/principle-encode-lessons-in-structure/SKILL.md)
- [`$principle-exhaust-the-design-space`](./skills/principle-exhaust-the-design-space/SKILL.md)
- [`$principle-experience-first`](./skills/principle-experience-first/SKILL.md)
- [`$principle-explain-the-number`](./skills/principle-explain-the-number/SKILL.md)
- [`$principle-fix-root-causes`](./skills/principle-fix-root-causes/SKILL.md)
- [`$principle-foundational-thinking`](./skills/principle-foundational-thinking/SKILL.md)
- [`$principle-guard-the-context-window`](./skills/principle-guard-the-context-window/SKILL.md)
- [`$principle-laziness-protocol`](./skills/principle-laziness-protocol/SKILL.md)
- [`$principle-make-operations-idempotent`](./skills/principle-make-operations-idempotent/SKILL.md)
- [`$principle-migrate-callers-then-delete-legacy-apis`](./skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md)
- [`$principle-minimize-reader-load`](./skills/principle-minimize-reader-load/SKILL.md)
- [`$principle-model-the-domain`](./skills/principle-model-the-domain/SKILL.md)
- [`$principle-never-block-on-the-human`](./skills/principle-never-block-on-the-human/SKILL.md)
- [`$principle-outcome-oriented-execution`](./skills/principle-outcome-oriented-execution/SKILL.md)
- [`$principle-prove-it-works`](./skills/principle-prove-it-works/SKILL.md)
- [`$principle-redesign-from-first-principles`](./skills/principle-redesign-from-first-principles/SKILL.md)
- [`$principle-separate-before-serializing-shared-state`](./skills/principle-separate-before-serializing-shared-state/SKILL.md)
- [`$principle-sequence-verifiable-units`](./skills/principle-sequence-verifiable-units/SKILL.md)
- [`$principle-subtract-before-you-add`](./skills/principle-subtract-before-you-add/SKILL.md)
- [`$principle-test-behavior-not-implementation`](./skills/principle-test-behavior-not-implementation/SKILL.md)
- [`$principle-type-system-discipline`](./skills/principle-type-system-discipline/SKILL.md)
- [`$recall`](./skills/recall/SKILL.md)
- [`$reflect`](./skills/reflect/SKILL.md)
- [`$reframe`](./skills/reframe/SKILL.md)
- [`$setup-pstack`](./skills/setup-pstack/SKILL.md)
- [`$sharpen`](./skills/sharpen/SKILL.md)
- [`$show-me-your-work`](./skills/show-me-your-work/SKILL.md)
- [`$statechart`](./skills/statechart/SKILL.md)
- [`$swarm`](./skills/swarm/SKILL.md)
- [`$tdd`](./skills/tdd/SKILL.md)
- [`$teach`](./skills/teach/SKILL.md)
- [`$technical-writing`](./skills/technical-writing/SKILL.md)
- [`$typescript-best-practices`](./skills/typescript-best-practices/SKILL.md)
- [`$unslop`](./skills/unslop/SKILL.md)
- [`$why`](./skills/why/SKILL.md)

</details>

## Attribution

The original engineering material is by **Lauren Tan (poteto)** and the pstack contributors. `LICENSE` retains `Copyright (c) 2026 Lauren Tan` and the complete MIT terms. The supplied upstream plugin metadata identifies version `0.15.49`; this port has its own `v0.1.0-alpha` version. This is an independent Codex port, not a claim of endorsement. Preserve `LICENSE` when redistributing. Platform-specific instructions have been adapted; the source checkout remains the reference for original wording.
