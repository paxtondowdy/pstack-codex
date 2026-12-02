---
name: no-comments
description: "Review comments with the Comment Sicko role, fix accepted findings, and offer encodings for claimed constraints."
---

# No comments

Apply the shared [execution-mode policy](../poteto-mode/references/execution-modes.md) before delegation. Inherit the caller’s resolved mode, or resolve it here; default **Eco**. Keep every applicable engineering and verification step while scaling agent overhead to complexity.

Apply Comment Sicko’s review rules. Act on accepted findings.

Use a fresh reviewer when the resolved mode and complexity justify one, or when explicitly requested. A direct pass is not an independent review.

## Scope

Use the caller's files or diff. Otherwise use the current diff against the base branch, default `main`, including the working tree.

## Steps

1. For a simple Eco pass, read the Comment Sicko role and review directly without application-code edits during the review. When independence is warranted or requested, spawn a native Codex subagent with the absolute path to the installed `agents/comment-sicko.md` role file and a read-only scope. Use the registered `comment-sicko` role when supported, or resolve its Markdown instructions from the package root and pass their path to the native spawn tool. Follow **poteto-mode** Subagents. If unavailable, perform the review sequentially and disclose the lack of an independent reviewer.
2. Inspect its report and diff. Reject application-code edits, scope escapes, exception-protected deletions, misstated `MUST KILL` reasons, and flags that treat kept intentional code as guilty. Reshape flags on our-code surprises stay actionable. Do not restore those comments. A keep survives only with proof it is about something we cannot change. Audit missed scoped lint and TypeScript suppressions. Correctness or safety suppressions stay actionable `MUST KILL`s. Restore deletions only with exact exceptions and scoped proof. Before accepting thin `IMPORTANT` or `do not remove` kills or keeps, trace their symbol or run `$why` on it. If a kill is ambiguous, do not restore. If a keep is refuted or still ambiguous, delete it. Revert and rerun one rejected report with the failure named. Reject a second, report it open, and fail `$no-comments`.
3. Fix trivial accepted flags directly by deleting a dead path, dropping a parameter, or using the real API. If any fix needs a shape, run `$architect` once for the accepted set and surrounding code. Stop at the sketch. Architect shapes. Step 4 implements.
4. Implement the smallest root-cause fix in scope. Remove every named workaround. If the root cause is out of scope, land the smallest in-scope fix and report the rest open. The **principle-fix-root-causes** and **principle-redesign-from-first-principles** skills guide intent only. Neither authorizes widening the fence nor fixing instances outside it. Never bolt on symptom guards.
5. Constraint comments say `do not remove`, `do not change wording`, or `talk to X before changing`. Leave keeps about things we cannot change. Offer the cheapest in-scope type, runtime, test, or CI lint. Wait for interactive approval. Unattended and eval require caller pre-approval. If approved, encode then delete. Otherwise delete, report the constraint open, and sketch out-of-scope work.
6. Report the deletion count, restored comments, reruns, architect sketch, fixes, encoding offers, encodings, unenforced constraints, and other open work.
