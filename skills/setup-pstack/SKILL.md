---
name: setup-pstack
description: Configure Eco, Standard, or Max execution mode and check pstack-codex installation and available subagents. Use for setup-pstack, changing pstack execution mode, or configuring roles.
---

# Setup pstack for Codex

Read the shared [execution-mode policy](../poteto-mode/references/execution-modes.md). The default is **Eco**, which keeps routine work direct and avoids unnecessary subagents. **Standard** uses proportional specialist work. **Max** preserves the full original engineering stages and justified panels. Every mode retains tests, runtime verification, and required independent reviews.

## Configure execution mode

1. Resolve current mode using explicit task choice > target project `.agents/pstack-codex/execution.json` > `~/.agents/pstack-codex/execution.json` > Eco. A task-only choice is not persistence authorization.
2. For a setup request, show the current choice and explain the three modes briefly. If the user has already selected one and requested persistence, use it. Otherwise retain the resolved valid choice, including a user preference when no project override exists; default to Eco only when no valid choice exists. Ask about a preference only when it matters and cannot be inferred.
3. Write a preference only as part of requested setup/configuration. Default to the target project file; do not create or modify the user-wide file unless the user explicitly requests a global/personal setting. A request to inspect setup is read-only. Use the shape `{ "mode": "eco" }`, changing the value to `standard` or `max` when selected. Parse and validate existing JSON first. Preserve unrecognized fields without interpreting them. Do not overwrite malformed JSON or an invalid `mode` value; explain it and request a concrete repair choice.
4. Re-read the saved JSON, verify that its `mode` field contains the selected supported value and that unrelated fields were preserved, and report the path and effective choice. A project override still takes precedence over a changed user preference. No model, reasoning effort, dependency, or service configuration changes with this setting.

## Check installation and capabilities

1. Locate this installed skill and verify its sibling skills and the package's two role files are readable. Use `scripts/install.py` from the original pstack-codex source distribution, following its README, when files are missing (the installer is not copied into the installed package); do not install globally without the user's approval.
2. Inspect the session's native subagent schema and permissions. The portable default is to inherit the parent model and reasoning level for every role. Report when subagents are unavailable. Do not assume the presence of a model-list API, cross-vendor models, background scheduling, or cloud workers.
3. If the user requests model overrides, use only models explicitly available in the current session, and only parameters the spawn tool accepts. Preserve the choice in the task brief. For durable project preferences, propose a scoped section in the project's `AGENTS.md`; make that edit only when requested. Never write an invented Codex config key. No setup file is required for the default inherited behavior.
4. Explain that panel members use independent briefs and worktrees, but the default does not establish model or vendor diversity. Pick a panel size that fits the session concurrency limit and the user's budget.
5. Check for a project `verify-*` skill or runtime harness. If absent and relevant, offer `$create-verification-skill`. For concurrency invariants or hard-to-reach states, offer `$create-formal-verification-skill`. Both create native project skills under `.agents/skills/`; they do not install toolchains without authorization.
6. Report the actual paths and capabilities checked, any missing tools, and the next prompt: `$poteto-mode <goal and done checks>`.
