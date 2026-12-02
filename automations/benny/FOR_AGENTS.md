# Benny entry point for Codex

This file describes a reusable workflow, not a standing authorization to act on Slack or a tracker.

Read [`skills/setup-benny/SKILL.md`](./skills/setup-benny/SKILL.md) before preparing a manual run. The user must identify the target repository and report. Use the installed pack under `.agents/pstack-codex/automations/benny/` or the explicitly supplied source path. Do not modify global settings or install services.

Preserve the original workflow intent:

- Triage one report from its full thread, inspect attachments, trace causes, classify, deduplicate, and prepare one concise verdict.
- Reproduce only a trusted bug or performance verdict. Observe the exact broken state twice through the real UI, retain evidence, and verify an existing fix rather than competing with it.
- Author a bounded fix only after confirmed reproduction and root-cause evidence; prove before and after behavior and prepare a draft pull request.
- Freeze source coordinates, preflight every authorized write, never post at the source-channel root, and prevent delegated workers from posting.
- Apply ownership gates, effort budgets, failure outcomes, and cleanup from the operational files.

Use [`configuration.example.yaml`](./templates/configuration.example.yaml) and the referenced feature-map and routing templates. Keep user-owned files outside the pack, for example under `.benny/`, and secrets in a secret manager or environment.

No automation is created or enabled here. No external write is authorized merely by loading this file or its configuration. Without an explicit request covering the write, produce a local draft and report the missing live step. Do not claim a posted verdict, filed ticket, opened PR, or successful UI reproduction without verifying it.
