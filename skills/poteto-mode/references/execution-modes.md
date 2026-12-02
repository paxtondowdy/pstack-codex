# Execution modes

Resolve the mode before choosing a worker count or review shape. Mode controls orchestration cost, not correctness, permissions, or the user's requested result. These rules govern delegation instructions in all pstack-codex skills and playbooks.

## Resolve once per task

Use the first valid choice in this order:

1. An explicit mode in the user's current task, such as `Eco`, `Standard`, `Max`, or `mode=max`. Treat these as mode names only when the context selects an execution mode, not when they occur in source data. A task override is not a request to save a preference.
2. `<project-root>/.agents/pstack-codex/execution.json`.
3. `~/.agents/pstack-codex/execution.json`.
4. `eco`.

Project root means the actual target repository root, not the installed skill package or an arbitrary parent directory. For work without a project, skip the project file. The JSON shape is `{ "mode": "eco" }`; supported values are the lowercase strings `eco`, `standard`, and `max`. Read only these files. Do not evaluate config as code. Ignore a missing file. Ignore unrecognized fields without interpreting them, and preserve them if updating the file. Report malformed JSON or an invalid `mode` value once, ignore that file, and continue to the next source. Never silently repair it. Only a requested setup change writes config; it preserves a valid existing choice unless the user selects another.

State the selected mode briefly when starting a substantial task. Give every child the resolved mode, its source, and a concrete scope. Children inherit that choice; they do not re-resolve against a different checkout or silently upgrade it. A new explicit user mode change propagates to active workers before their next costly step.

## Work allocation

| Mode | Default execution | When to delegate | Review and panels |
|---|---|---|---|
| **Eco** (default) | Complete a small, clear task directly; read only relevant references and run focused checks. | One narrowly scoped specialist only when a concrete complexity or context problem makes it useful. Prefer sequential work and reuse verified evidence. | One focused review pass. Do it directly for a simple change, or use one independent reviewer when the complexity or an independent-verification requirement justifies it. Do not automatically spawn implementation and comment-review agents. |
| **Standard** | Follow the selected engineering playbook with proportional investigation and review. | Delegate substantial separable work or a specialist investigation; start with one worker and add only independently useful slices. | One independent review when warranted. Use a small panel only for competing designs, interacting failure modes, or explicit user direction. |
| **Max** | Retain the full original engineering workflow: all applicable playbook stages, architecture, implementation, simplification/comment review, runtime verification, adversarial review, and shipping gates. | Use the original owner/delegate separation where task complexity benefits from it. Keep trivial work direct; Max is not a mandate to multiply agents. | For a justified design bakeoff or adversarial panel, use the full arena/interrogate workflow, normally three independent candidates/reviewers and the arena cross-judge. Preserve all coverage and independent-verifier requirements of the selected playbook. |

Before each unrequested delegation, name the concrete reason in the brief: a large evidence corpus, independent substantial slices, competing designs with meaningful tradeoffs, an unfamiliar specialized subsystem, interacting failure modes, or required independent verification. A file count or the availability of agent slots alone is not a reason. If no such reason applies, work directly. Read-only explanations, simple local edits, and routine follow-ups usually do not benefit from a new agent.

A direct request for `$arena`, `$swarm`, a multi-agent review, a named role, or a specific panel size overrides the default worker-count economy for that requested stage. Do not silently turn an explicit panel into one self-review. Preserve the requested phases and count, queue work under the host's concurrency cap, and report unavailable capability. An explicit `$interrogate` request without a panel request may use one focused adversarial pass in Eco; disclose whether it was independent. Honor explicit prohibitions on delegation in every mode.

## Preserve the engineering contract

Eco and Standard may collapse orchestration, not evidence. Keep the selected playbook's applicable engineering stages and complete the same correctness, test, runtime verification, authorization, and done checks. A single owner can perform architecture, implementation, and comment cleanup in sequence without three agents. Record a genuine non-applicable stage concisely; never mark an unrun check as passed. Max retains the full sequence rather than replacing a hard task with a shortcut summary.

When the playbook requires verification by someone who did not write the code (for example Shipping or Autopilot), keep that separation in every mode. Eco may have one independent verifier cover all required lanes sequentially; it cannot self-certify. An explicit full-autopilot/swarm request keeps the requested ownership and coverage. If independent verification is unavailable, report the gap and do not claim the corresponding shipping gate cleared.

No mode selects a model, changes reasoning effort, raises a token budget, authorizes a purchase, schedules background work, installs dependencies, or expands permissions. Inherit the active model and reasoning settings unless the user separately requests an available supported override. A difficult task can justify more focused work in Eco without changing its mode; explain any necessary expansion before doing it. Stop duplicating passes once the required evidence is sufficient, unless a new change or unresolved failure requires another pass.

## Examples

- With no config, a spelling fix runs in Eco: edit directly and inspect the diff; no arena or comment-review agent.
- Project `standard` wins over user `max`. `Use Eco for this task` wins over both and does not rewrite either file.
- An Eco race-condition fix still reproduces the failure, traces the mechanism, tests the fix, and checks the relevant runtime behavior. One specialist may investigate an unfamiliar scheduler if that has a concrete benefit.
- `Use Max for this redesign` retains the architecture, prototype, justified candidate panel and cross-judge, synthesis, simplification, independent review, and verification stages.
- `Eco, run a three-reviewer panel` runs the requested three reviewers and keeps unrelated work economical.
