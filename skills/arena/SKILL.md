---
name: arena
description: "Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. Use for $arena, 'arena this', 'throw it in the arena', or when one attempt at a non-trivial artifact would lock in the wrong shape."
---

# Arena

Apply the shared [execution-mode policy](../poteto-mode/references/execution-modes.md) before delegation. Inherit the caller’s resolved mode, or resolve it here; default **Eco**. Keep every applicable engineering and verification step while scaling agent overhead to complexity.

Open a plan or checklist with one entry per phase (Frame, Fan out, Cross-judge, Pick, Graft, Verify) before launching anything.

## Phase A: Frame

Every candidate gets the same prompt, so the prompt is the contract.

1. State the artifact each candidate is producing.
2. Derive the rubric, 3-6 concrete gradeable criteria for what success looks like on *this* task. It is the picker's tool in Phase D. Candidates only see the task.
3. An explicit arena request preserves this full candidate/judge workflow in every mode. When reached automatically, use it only for a complexity-justified comparison; otherwise compare the relevant alternatives directly and disclose that no arena ran. Choose the requested count, otherwise two independent candidates for a small comparison or three for a justified Max panel. Inherit the parent model per the **poteto-mode** Subagents section. Use different supported models only when the user requested them and the session permits them. State when the panel lacks model diversity.
4. Give each candidate its own output location (a git worktree where possible, otherwise `/tmp/arena-<slug>/candidate-<n>/`), per the **separate-before-serializing-shared-state** principle skill.

## Phase B: Fan out

Spawn N native Codex subagents, within the concurrency limit, each with the task, shared grounding path, isolated output path, and instructions to produce the artifact and a short rationale naming rejected alternatives. Follow the **poteto-mode** Subagents section. Queue remaining candidates when slots are full.

If a candidate produces no output, proceed with N-1 and note the dropout.

## Phase C: Cross-judge

After Phase B completes, spawn a fresh independent judge with a read-only brief. Give it the rubric and candidate paths without their authors or the parent's preference. Inherit the model unless a supported user-selected alternative is available. State that independence of context is not cross-vendor validation. The judge scores each criterion and recommends a base. If no subagent tool is available, disclose the missing independent judge and score sequentially.

## Phase D: Pick a base

Read every candidate end to end before picking. Score each against the rubric criterion by criterion, not on holistic feel, and compare with the cross-judge when Phase C ran one. Agreement on the base confirms the pick. Disagreement means one of you is biased or the rubric was ambiguous. Read both rationales before deciding.

Pick the base a future maintainer can extend most easily without breaking invariants. When two feel tied, prefer the cleaner boundary or smaller API, per the Laziness Protocol.

## Phase E: Graft

Walk each losing candidate once more for what is worth porting into the base, usually one or two things per candidate, not most of it. Fold each graft in by hand, per the **redesign-from-first-principles** principle skill, so the result stays coherent under one mental model. Don't paste mechanically.

If the candidates converge on one shape, that is strong agreement. Note it and ship the consensus shape. No graft is needed. If they wildly diverge, Phase A was under-specified. Reframe and re-run rather than averaging the divergence.

## Phase F: Verify

Verify the synthesized artifact like any other output, per the **prove-it-works** principle skill. If verification finds a problem the arena missed, either Phase A was wrong (re-frame and re-run) or a candidate caught it and you missed the graft (go back to Phase E). Don't paper over it.

## Outputs

One synthesized artifact, with a short synthesis note alongside naming the base and why, the cross-judge's verdict or that Phase C skipped the judge, each graft with its source candidate, what was rejected and why, any convergence or dropouts, and the verification result.
