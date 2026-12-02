# Set up pstack-codex

This port packages pstack as native Codex skills. The original source remains in `pstack/`; the MIT license is preserved in this port.

## Review and install locally

In the downloaded source distribution, inspect `pstack-codex/scripts/install.py`, then preview the project installation:

```sh
python3 /path/to/pstack-codex/scripts/install.py --project /absolute/path/to/project --mode eco
```

After reviewing the plan, apply it:

```sh
python3 /path/to/pstack-codex/scripts/install.py --project /absolute/path/to/project --mode eco --apply
```

The installer script remains in the source distribution, not beside the installed README. `--mode eco|standard|max` chooses the initial execution mode and defaults to Eco; an existing configuration is preserved.

The installer exposes skills under the project's `.agents/skills/` and installs supporting role prompts and documentation under `.agents/pstack-codex/`. It does not install dependencies, change model settings, or enable services. Existing conflicting files are not overwritten. User-wide installation requires a separate explicit choice; do not run it before approval.

## Check available capabilities

Open a fresh Codex session in the target project and invoke:

```text
$setup-pstack
```

Setup checks available skills, delegation, verification, and project guidance. Workers inherit the session model by default. No vendor-specific model slugs or reasoning budgets are installed. An explicit override must be supported by the current tool schema and permitted by the session.

Project `.codex/agents/` TOML definitions preserve the `poteto-agent` and `comment-sicko` roles. Native subagents use those custom roles when the host supports them; otherwise the brief directs the worker to read the role prompt. They are not registered through Cursor's `subagent_type` field. If delegation is unavailable, Codex performs the workflow sequentially and identifies the missing independent review.

## Choose an execution mode

| Mode | When to use it | Workflow |
| --- | --- | --- |
| Eco (default) | Routine work or when conserving usage matters | Keep the process focused; avoid unnecessary panels, repeated reads, and delegation. |
| Standard | Work that benefits from selective independent scrutiny | Add review or parallel work where the complexity and expected evidence justify it. |
| Max | Complex work needing the full original pstack workflow | Apply the original playbook and review depth, while delegating only when complexity justifies it. |

Every mode retains required tests, verification, and permission boundaries. Eco does not permit declaring unverified work complete. Max does not authorize external writes or launch agents for simple work merely to fill a panel.

The mode resolves from the first applicable source:

1. An explicit choice in the current task, such as `$poteto-mode mode=max ...`.
2. Project `.agents/pstack-codex/execution.json`.
3. User `~/.agents/pstack-codex/execution.json`.
4. Eco.

Use `$setup-pstack` to configure the project default, or edit the project file directly:

```json
{"mode": "standard"}
```

Allowed values are `eco`, `standard`, and `max`. A task override applies to that task and does not rewrite the saved default. Do not change user-wide configuration before approval.

## Add project verification when useful

Use `$create-verification-skill` to create a project-local `.agents/skills/verify-<app>/` workflow that launches the app, drives behavior, captures proof, and cleans up. Use `$create-formal-verification-skill` when concurrency, retries, state machines, or parsers need a bounded formal property check. Neither installs a toolchain without authorization. See [Verify and ship](./06-verify-and-ship.md).

## Run your first task

```text
$poteto-mode add a --json flag to this command. text output stays byte-identical. verify both.
```

The coordinator reads the Feature playbook and keeps its checks in the available planning tool or a written checklist. Continue in the same conversation, or invoke the skill again when resuming without its context. There is no Cursor custom-mode keyboard shortcut or persistent mode installed by this port.

Use fewer reviewers for routine work and independent reviewers when they provide meaningful evidence. See [compatibility and limitations](../COMPATIBILITY.md) before depending on host-specific features.

Next: [Route work through `$poteto-mode`](./02-poteto-mode.md).
