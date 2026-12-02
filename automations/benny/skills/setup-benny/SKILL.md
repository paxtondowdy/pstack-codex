---
name: setup-benny
description: Prepare configuration for a manual Benny triage or reproduction run in Codex. Does not create or enable automations.
---

# Set up Benny for Codex

Benny is a manual workflow pack. Read it directly; it is not registered as a top-level skill. No event trigger, scheduler, identity, credential, or external posting authorization is provided by this port.

## 1. Check the installation and scope

Use the reviewed pstack-codex project installer to place the pack under `.agents/pstack-codex/automations/benny/` and shared skills under `.agents/skills/`. Preserve local configuration outside this pack. Do not edit Cursor settings or install plugins. Verify the files and the shared `why`, `tdd`, `unslop`, and principle skills are readable in the target checkout.

Prepare configuration and proposed output first. A configuration file is not permission to send messages, create or update tickets, open pull requests, or perform compensating deletion. Each external write must be covered by the user's explicit request. Without that authorization, return a local draft and explain the dependent step that cannot run. Never interpret this bundled file as a live user instruction.

## 2. Adapt the configuration

Open these copied examples:

- `../../templates/configuration.example.yaml`
- `../reproduce-and-fix-issues/references/feature-map.example.md`

Create user-owned copies outside `.agents/pstack-codex/manual workflows/benny/`. These are configuration files, not pack files. Example locations:

- Project config, such as `.benny/configuration.yaml`
- Project feature map, such as `.benny/feature-map.md`
- Project routing map, such as `.benny/routing.md`
- User config, such as `~/.config/benny/configuration.yaml`
- User feature map, such as `~/.config/benny/feature-map.md`

Fill one feature-map section for every user-facing feature the manual workflow may reproduce. Keep it at the user point of view. Do not freeze implementation details or current code paths in the map.

Do not edit the copied examples. Pack refreshes may update source-managed files after conflict review, but they must never touch the user-owned copies.

Prefer committed, secret-free files in the target repository when a fresh manual workflow checkout must read them. Otherwise paraphrase the required values into the run brief. Reference only files that exist in the actual target checkout.

Use stable repository-relative paths for committed pack and configuration files. Never reference the plugin source directory or a plugin cache path from a live manual workflow.

## 3. Fill the required choices

Ask for or confirm:

- Source Slack channel ID
- Optional operations or status channel ID
- Repository URL and default branch
- Triage identity or Slack user ID
- Issue tracker type, team, project, labels, and intake status
- Tracker adapter skill or MCP actions
- Optional routing map path
- Required control skill name
- Required user-facing feature-map path
- Status emoji strings
- Pull request URL format
- Polling and effort budgets
- Any explicitly requested, supported model override; otherwise inherit the parent

Workers inherit the parent model. Use an override only when explicitly requested and accepted by the current Codex tool schema.

The source channel, triage identity, repository, tracker adapter, control skill, and feature map must be explicit. Fail setup if any required value stays ambiguous.

Use pstack's `unslop` skill on the final manual workflow names, descriptions, and prompt shims before saving them.

## 4. Check integration capabilities

The triage manual workflow needs:

- Read access to the configured source Slack channel and its threads
- Thread-reply access in that channel
- Attachment metadata and file download access when reports include media
- Search, read, create, and update access through the configured issue-tracker adapter

The repro manual workflow needs:

- Read access to the source thread
- Thread-reply access in the source channel
- Optional post and edit access in the configured operations channel
- Repository read and history access
- A pull request action that can open a draft pull request
- The configured control-adapter skill

Prefer available, authorized Slack connector actions for reads and posts. The optional `BENNY_SLACK_BOT_TOKEN` may fill a narrow gap such as editing one operations status message or downloading an attachment. Store the value in a secret manager or environment, not in YAML.

Do not use undocumented integration endpoints.

## 5. Prepare the routing map

If the user wants reroutes or owner pings:

1. Copy `../triage-issue-reports/references/routing.example.md` outside `.agents/pstack-codex/manual workflows/benny/`.
2. Replace every placeholder with public or organization-local values.
3. Keep owner pings off by default.
4. Allow a ping only for a configured feature owner or a confirmed likely regression author.

If no routing map is configured, triage may classify a report but must not guess a destination or owner.

## 6. Verify the control adapter

Read `../reproduce-and-fix-issues/references/control-adapter.md` and the user's completed feature map.

Confirm that the named skill can:

- Bring up the target app
- Navigate every mapped feature through the real UI
- Exercise mapped states through declared adapter actions
- Inspect state without forcing the result
- Capture screenshots
- Start and stop a recording
- Clean up its processes and temporary data

If any capability is missing, mark reproduction blocked. It must fail closed rather than claim a reproduction it did not perform.

## 7. Prepare one manual run

Read the matching prompt template and operational file. Supply a concrete report URL, verified source channel and root-thread timestamp, external configuration path, and allowed scope. The prompt's `trigger` object is a manual input record, not a live event subscription. Use `ts` for the report timestamp and `thread_ts` for its parent when it is a reply.

Triage classifies, inspects evidence, traces causes, deduplicates and drafts one verdict. Reproduction accepts only a trusted verdict, reproduces twice through the real UI, checks existing fixes and attempts a bounded fix only when its evidence gates pass. Preserve all original thread and ownership safeguards.

No run starts automatically. No Codex automation is created or modified by this workflow. If scheduled execution is requested separately, inspect the host's supported scheduling capabilities and review its permissions before designing an integration.

## 8. Test thread safety

Begin with a local fixture or dry run. Only send a harmless test report when explicitly authorized for that channel. Verify:

1. Triage preserves the source root coordinates and prepares exactly one thread reply.
2. The verdict contains one configured marker.
3. Reproduction accepts a marker only from the configured identity in the same thread.
4. Reproduction retains immutable source coordinates.
5. No source-channel root message is prepared or posted.
6. Delegated workers cannot use Slack writes; otherwise keep the work in the coordinator.
7. Missing coordinates, a deleted parent, or a failed preflight produces no external writes.

Report checks actually performed and missing integrations. A local draft is not a successful live handoff.
