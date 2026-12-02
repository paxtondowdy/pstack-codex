---
name: how
description: "Use for \"how does X work\", code walkthroughs before changing something, and placement / ownership / layering questions (\"where should this live\", \"which package owns this\", \"is this the right layer\"). Explains subsystem architecture, runtime flow, onboarding mental models. Use why for motivation."
---

# How

Apply the shared [execution-mode policy](../poteto-mode/references/execution-modes.md) before delegation. Inherit the caller’s resolved mode, or resolve it here; default **Eco**. Keep every applicable engineering and verification step while scaling agent overhead to complexity.

Explore the codebase to answer "how does X work?" questions.

If the scope is ambiguous, state your interpretation and explore. The user can redirect.

## 1. Explain

For a focused question, explore and explain directly with the read-only brief below. Spawn one specialist only when the scope or context volume justifies delegation under the resolved mode, or the user explicitly requests an independent explanation. Give it the user's question and this brief:

> You are writing an architectural explanation for a senior engineer. Explore the codebase and write an explanation that a senior engineer unfamiliar with this area could read and walk away with a solid mental model. They should understand the architecture well enough to start working in it confidently. You have read-only access to the codebase.

## 2. Present

Present the direct explanation or delegated output. Light edits for clarity or context from the conversation are fine. Do not substantially rewrite it.
