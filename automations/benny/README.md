# Benny manual workflows for Codex

Benny preserves pstack's two workflows for Slack issue reports: triage with deduplication and cause-aware routing, then exact UI reproduction, verification, and a bounded draft fix.

This port does not install a scheduler or event trigger. Point Codex at [`FOR_AGENTS.md`](./FOR_AGENTS.md) and request a manual run. Setup prepares configuration and validates available integrations. External posts, tracker writes, and pull requests require explicit authorization for the run; otherwise the result is a local draft.

The project installer preserves this pack under `.agents/pstack-codex/automations/benny/`. Keep user configuration under `.benny/` or another explicitly chosen location outside the pack. Keep secrets outside committed files.

Read [setup](./skills/setup-benny/SKILL.md), [triage](./skills/triage-issue-reports/SKILL.md), and [reproduction](./skills/reproduce-and-fix-issues/SKILL.md). UI recording and connector access are optional host capabilities; when a required capability is missing, stop the dependent step and report it.
