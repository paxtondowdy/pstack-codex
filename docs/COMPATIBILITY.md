# Codex compatibility and limitations

pstack-codex preserves the engineering skills, 22 playbooks, two agent roles, and MIT license. It changes host integration rather than pretending Cursor APIs exist in Codex. Runtime tools and permissions remain authoritative.

| Original capability | Codex port |
| --- | --- |
| Slash skills and Cursor plugin discovery | Native `SKILL.md` folders installed under project `.agents/skills/`; invoke `$skill-name`. |
| Cursor agent files and `Task` / `subagent_type` | Project `.codex/agents/*.toml` role definitions plus scoped briefs through the native session subagent API. Hosts without custom-agent selection can read the preserved role prompt in the brief. |
| Per-vendor model slugs and `.mdc` model rule | Inherit the parent model. Use an override only when explicitly selected and accepted by the current session schema. |
| Cross-vendor review panels | Independent Codex reviewers. These are not evidence of model-vendor diversity. |
| Cursor custom modes and keyboard shortcuts | Explicit skill invocation and ordinary task continuation. No persistent-mode shortcut is installed. |
| Cursor `/loop`, Projects, cloud workers and wake events | Sustained work in the active session, scoped subagents, Git worktrees, decision logs and resume notes. No background persistence or scheduler is supplied. |
| Cursor Bugbot trigger/configuration | Inspect existing forge checks and review comments with available tools. Independent review is not a Bugbot run. Do not claim a required external check passed if it is unavailable. |
| Cursor transcript paths | Current conversation, user-provided exports or an available authorized history tool. No guessed Codex database path or guaranteed history access. |
| `cursor-team-kit` deslop and control skills | Direct code review; terminal, browser or computer tools exposed by the session. UI/video verification remains blocked if the required capability is absent. |
| Built-in Cursor skill creation | Native skill authoring, using `skill-creator` when available; validate frontmatter and references. |
| Cursor Automations / Benny events | Preserved manual triage and reproduction workflows. No triggers, scheduling, identities, Slack credentials or external writes are installed or authorized. |
| Grok Bot routines and sender-key handoff | User-supplied authorized integration or a local mock. No invented webhook or backend endpoint. |
| External GitHub / Slack / tracker / browser access | Optional connected tools or separately installed authenticated CLIs; never bundled or assumed. |

## Execution modes

Eco is the default. Standard adds selective independent scrutiny, and Max retains the full original engineering workflow. All modes require appropriate tests and verification. Delegation is justified by complexity rather than mode alone; Max does not require spawning agents for simple work.

Resolve the mode from an explicit task choice (`$poteto-mode mode=max ...`), then project `.agents/pstack-codex/execution.json`, then user `~/.agents/pstack-codex/execution.json`, then Eco. The JSON format is `{"mode":"eco"}` with `eco`, `standard`, or `max`. The installer initializes this file with `--mode` (Eco by default) and preserves an existing choice. `$setup-pstack` can update the project choice. These modes control workflow depth, not model IDs, hidden reasoning settings, or permissions.

## Operational boundaries

The port does not expand permission to publish, merge, deploy, post messages, delete worktrees, install dependencies, or edit user-wide settings. A request for unattended work does not override these boundaries. Missing evidence is reported as missing; it must not be converted to a passing gate.

Native subagents can share files and inherited access. Role instructions alone are not sandbox enforcement. Assign disjoint scopes or separate worktrees, use a supported read-only sandbox when available, and inspect returned changes. Benny does not delegate a code worker that cannot exclude Slack credentials and writes.

Some preserved helper scripts require Bun, Git, GitHub CLI, Java/TLC, Lean, or other external toolchains. Their presence does not mean they were executed or dependencies installed. Review each script and its command path before running it. Consult the port's test report for what was actually exercised.

The guide's original illustrations are retained assets; text drawn inside them may still depict Cursor-era slash commands. Use the adjacent Codex text for executable instructions.

## References

The native skill format and project discovery follow [Build skills](https://learn.chatgpt.com/docs/build-skills.md). Agent behavior follows the tools exposed by the running Codex session; see [Codex subagent guidance](https://learn.chatgpt.com/docs/agent-configuration/subagents.md). These links describe product capabilities, not guarantees that every host exposes every feature.
