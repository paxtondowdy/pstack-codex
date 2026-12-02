---
name: poteto-help
description: Help choose a pstack-codex skill, playbook, or principle and explain local setup.
---

# Poteto help

Answer the question without starting a costly workflow unless the user asks for work. Read the skill you recommend before describing it. Link its actual installed file, not the upstream Cursor copy.

Use `$poteto-mode <goal and done checks>` for rigorous engineering work. Install with this package's reviewed installer, scoped to the target project. `$setup-pstack` checks installation and capabilities. Skills are discovered under `.agents/skills/`. Explicit-only skills retain that policy through `agents/openai.yaml`; there is no assumed sticky Custom Mode.

The execution default is Eco: work directly on small tasks and delegate only for a concrete complexity benefit. Standard uses proportional specialists; Max preserves the full original workflow and justified panels. Use `$setup-pstack` to save a project preference or say “use Max for this task” for a temporary override. Read the [execution-mode policy](../poteto-mode/references/execution-modes.md) for precedence and exact config paths. All modes preserve verification.

The default inherits the parent model. Native subagents use separate briefs and explicit worktrees; they do not automatically get separate machines. Model diversity and unattended scheduling require capabilities actually available in the host. See the package's compatibility documentation for missing integrations. Use a scoped runtime harness, available computer/browser tools, and the repository checks for verification.

## Choose a skill

| The user wants to | Skill |
|---|---|
| Do any non-trivial task with rigor | [`$poteto-mode`](../poteto-mode/SKILL.md) |
| Check that the agent understood their goal and the problem before it starts | [`$in-your-own-words`](../in-your-own-words/SKILL.md) |
| Get a prompt rewritten deeper, not bigger, before sending it: what a top professional would add, their raw material and methods, and an outside check. It returns the prompt and doesn't do the task | [`$sharpen`](../sharpen/SKILL.md) |
| Learn the expert words for what they're building, including words borrowed from neighboring fields, with every cited source checked, and get their description rewritten with them | [`$reframe`](../reframe/SKILL.md) |
| Know how code works now, or where new code should live | [`$how`](../how/SKILL.md) |
| Know why code is shaped this way, or where a number came from | [`$why`](../why/SKILL.md) |
| Understand a change or subsystem, explained plainly | [`$teach`](../teach/SKILL.md) |
| Catch up on their own recent work on a topic | [`$recall`](../recall/SKILL.md) |
| Catch up on what changed in this chat since their last message, in plain words and small visuals, with every item waiting on them listed and decidable from the reply alone | [`$ketchup`](../ketchup/SKILL.md) |
| Catch up like `$ketchup`, in a short subtitled video of slides, with the waiting calls as text under it | [`$ketchup-video`](../ketchup-video/SKILL.md) |
| Know what a small diff could break outside itself | [`$blast-radius`](../blast-radius/SKILL.md) |
| Settle types and module shape before code that crosses a function boundary | [`$architect`](../architect/SKILL.md) |
| Get several attempts at one brief, merged into the best one | [`$arena`](../arena/SKILL.md) |
| Run parallel checks over slices, or race workers, as native subagents with assigned worktrees | [`$swarm`](../swarm/SKILL.md) |
| Have independent reviewers inspect a diff and try to break it | [`$interrogate`](../interrogate/SKILL.md) |
| Fix a bug test-first when a cheap local test exists | [`$tdd`](../tdd/SKILL.md) |
| Apply TypeScript rules to `.ts` or `.tsx` work | [`$typescript-best-practices`](../typescript-best-practices/SKILL.md) |
| Strip comments before review, using a reviewer that didn't write them | [`$no-comments`](../no-comments/SKILL.md) |
| Clean AI tells out of prose | [`$unslop`](../unslop/SKILL.md) |
| Write docs, an RFC, a README, a PR description, or a commit message to a standard | [`$technical-writing`](../technical-writing/SKILL.md) |
| Hear the last reply again in plain words | [`$bro`](../bro/SKILL.md) |
| Give agents a scripted way to drive the app and prove behavior | [`$create-verification-skill`](../create-verification-skill/SKILL.md) |
| Bring a verification skill and its feature map back in line with the app | [`$maintain-verification-skill`](../maintain-verification-skill/SKILL.md) |
| Formally verify a race, invariant, or other property that tests rarely reach | [`$create-formal-verification-skill`](../create-formal-verification-skill/SKILL.md) |
| Bring a formal verification back in line after the code it covers changed, and learn whether a failure is drift or a bug | [`$maintain-formal-verification-skill`](../maintain-formal-verification-skill/SKILL.md) |
| Show a TLA+ model or a Lean 4 proof as Mermaid charts, with the shortest path to each rule break or unproven gap | [`$statechart`](../statechart/SKILL.md) |
| Vet a performance number before reporting or acting on it | [`$benchmark-checklist`](../benchmark-checklist/SKILL.md) |
| Run a large or cross-cutting change, or one to review after stepping away | [`$figure-it-out`](../figure-it-out/SKILL.md) |
| Keep a decision log during a run, and review it afterward | [`$show-me-your-work`](../show-me-your-work/SKILL.md) |
| Pick a model for each role and a reasoning budget | [`$setup-pstack`](../setup-pstack/SKILL.md) |
| Turn their own working habits into a personal mode skill | [`$automate-me`](../automate-me/SKILL.md) |
| Turn what a finished task taught into skill edits | [`$reflect`](../reflect/SKILL.md) |
| Stop agents from repeating the same mistakes in this repo | [`$correct`](../correct/SKILL.md) |
| Build a page whose buttons wake a Grok Bot over a webhook | [`$make-bot-ui`](../make-bot-ui/SKILL.md) |
| Find their way around pstack | `$poteto-help` |


Read the sibling skill frontmatter for any omitted skill. Principles are the `principle-*` skills. Playbooks live under `../poteto-mode/playbooks/`, including investigation, bug fix, feature, refactoring, performance, shipping, and session pickup. A playbook is selected by the task, not by a separate slash command.

For durable behavior, propose scoped project AGENTS.md guidance only when requested. For a plan without implementation, use the multi-phase-plan playbook. For a stalled long run, restate a checkable done condition and inspect the latest evidence. Missing runtime proof is a gap even when CI passes.

Give one concrete example prompt and the relevant file link. The prompting and recipes references contain more examples, subject to the Codex capability limits above.
