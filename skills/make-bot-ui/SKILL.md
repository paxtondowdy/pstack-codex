---
name: make-bot-ui
description: Build a small UI that calls a user-provided bot webhook through a server, keeping credentials off the browser.
---

# Make a bot UI

The upstream Grok Bot routine editor, secret-request cards, and webhook wake format are not native Codex capabilities. Do not call invented tools or assume a webhook endpoint. If the user needs those exact integrations, report the missing capability and require an existing provider endpoint or documented authorized connector before proceeding with that portion.

1. Define the button actions and a small JSON request schema. Treat webhook input as untrusted data.
2. Obtain the endpoint and authentication contract from the user's provider documentation or authorized connector. Do not ask the user to paste secret values into chat. Use server-side environment variables or the project's existing secret manager; never log or commit credentials.
3. Build the UI and a local server. The browser calls the server, which validates the action and posts the payload with the provider's documented headers, a timeout, and explicit error handling. Do not invent success codes or authentication headers.
4. Bind locally by default. Expose it on an existing Tailscale network only when requested and authorized. Inspect existing setup before proposing changes. Installing Tailscale, changing host networking, or adding a node requires the relevant authorization; never pipe a remote installer to a privileged shell.
5. Test the UI locally with a fake endpoint. Test a live endpoint only with an authorized harmless payload. Report which path was actually tested and any missing bot-side setup.

Keep the original goal: buttons wake the bot, secrets remain on the server, errors are visible, and the UI is verified through the user's real flow. Provider-specific scheduling and wake processing must be implemented by that provider, not simulated as a Codex feature.
