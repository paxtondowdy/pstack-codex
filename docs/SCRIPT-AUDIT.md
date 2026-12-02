# Script review

Reviewed the supplied source before executing any inherited script. The review covered executable launchers, shell helpers, package manifests, process and filesystem boundaries, imported helper modules, test harnesses, and executable fixtures. No original `pstack/` script was executed by the audit pass. This is a static execution-risk review, not a proof of correctness of every algorithm.

`../source-manifest.json` records SHA-256 hashes for all 642 original files, including hidden manifests. Keys are paths relative to the original `pstack/` directory. Compare the complete file set and hashes to verify that the source remains unchanged. The MIT license is included in that snapshot.

## Findings and execution boundaries

| Component | Original behavior and review finding | Test or operating boundary |
| --- | --- | --- |
| `skills/show-me-your-work/scripts/log.sh` | Creates the requested parent directory and appends a TSV header and row. Replaces embedded tabs/newlines and quotes spreadsheet formula prefixes. No network or subprocess beyond standard shell utilities. | Use a temporary output file; test append preservation, six-column rows, and formula escaping. Do not target an existing unrelated file. |
| `skills/poteto-mode/scripts/worktree-audit.sh` | Reads Git worktrees and status, runs `git fetch` for an `origin/*` base, queries `origin` or `gh`, and searches Cursor transcripts. Despite its read-only description, fetch updates Git remote refs. Uses a temporary PR file and removes it. Whitespace parsing of worktree paths is a limitation. | Syntax-check without execution. Use a disposable repository and mocked external commands for behavioral tests. Treat buckets as suggestions, never authorization to delete worktrees. |
| `skills/poteto-mode/scripts/watch-pr/watch-pr` and `bootstrap.ts` | Bun launcher originally installed dependencies automatically using `bun install --frozen-lockfile`, wrote a marker in `node_modules`, and restarted itself. Even requesting help could install packages. | Automatic installation must be disabled in the port. Provision dependencies separately only when authorized. |
| `watch-pr/cli.ts`, `github.ts`, `policy.ts`, `render.ts`, `types.ts` | CLI parses polling options; GitHub adapter runs Git remote lookup and read-only `gh pr`/GraphQL queries. Policy and render modules operate on supplied facts. No merge, comment, or thread-resolution mutation in the reader. Bugbot detection parses existing remote data and is not a Codex Bugbot integration. Default polling timeout is unlimited. | Use fake readers/clocks for unit tests. Live invocation needs GitHub authentication and network; set a finite timeout. Bun and commander are needed for the upstream suite. |
| `skills/statechart/scripts/statechart` | POSIX launcher selects an already available compatible Node, Bun, or Deno runtime. Deno is launched with read/write/run/env permissions. No installer in the launcher. | `sh -n` is safe; Node 24.15.0 is available in the review environment. |
| `statechart.ts`, `worker.ts`, `janitor.ts`, `kill.ts` | Creates staging and temporary directories; spawns a detached worker and janitor; kills their process groups on shutdown; publishes generated output only to a new/empty directory. Cleanup recursively removes its supplied temporary paths. `worker.ts` dynamically imports a caller-supplied view module. | Run only the public launcher, not janitor/worker with arbitrary paths or PIDs. Review view modules as executable code. CLI tests exercise process termination and require subprocess support. |
| Statechart `run.ts` | Reads specs/config; original resolver could install pinned Java/TLC using `mise install`. Runs SANY/TLC in temporary directories, writes generated configs and logs, then cleans them up. | Disable implicit installs in the port. For live checks, supply an approved Java executable and existing `TLA2TOOLS` jar. Models/toolchains are executable inputs, not inert documents. |
| Statechart `lean/run.ts`, `lean/toolchain.ts`, `lean/Extract.lean` | Discovers Lean package roots, verifies a supported toolchain, originally installs missing Lean via mise, invokes `lake setup-file`, and runs the Lean extractor. Extractor reads and elaborates the source, writes NDJSON facts. Replay mode reads committed facts; custom-extractor env setting executes a supplied file. | Disable implicit installs. Live checks can execute project Lake/Lean code and may write build state or fetch dependencies through those tools. Review projects first. Replay tests do not prove live Lean elaboration. |
| Statechart IR, pipelines, frontends, backends, passes (including Lean) | Pure graph parsing, transformation, validation and rendering code; boundary scan found no direct network/process/filesystem APIs. View callbacks are supplied by the caller. Pipeline tests also check import/runtime boundaries. | Suitable for local dependency-free Node tests. This does not sandbox arbitrary view callbacks. |
| `test/java.ts`, `test/tlc.ts`, `test/ConfigOracle.java` | Java shim can replay fixture outputs or run real Java and record results, depending on environment. TLC helpers create temporary specs and invoke the supplied Java/jar. Oracle reads config paths from stdin and prints parsed facts. | Do not enable fixture recording against original source. Use only reviewed copied fixtures or a temporary corpus. |
| `test/corpus/*/view.mjs` | Nine tiny label/state formatting modules, no imports or external I/O. | These committed view fixtures are suitable for replay tests. |
| `test/render.test.ts`, `test/lean-render.test.ts` | Original tests invoke `npm install` into `XDG_CACHE_HOME/statechart` or the user's `~/.cache/statechart`. Downloads Pele, Mermaid, jsdom, and dependencies. | Exclude from offline default validation. Do not run until dependency installation and cache destination are approved. |
| Other statechart test files | Pure unit tests, fixture replays, process-control tests, fuzz tests, and opt-in live toolchain tests. Several fuzz tests import `fast-check`; live tests depend on `TLA2TOOLS` or `LEAN_SYSROOT`. | Run an explicit reviewed subset rather than the broad package test command. A skipped live test is not live verification. |
| Package manifests and lockfiles | Poteto tools pin commander 14.0.0 but list latest TypeScript/Bun type development dependencies. Statechart development dependency is fast-check 4.5.3. | No dependencies were installed during this audit. Preserve lockfiles and inspect dependency changes separately. |

## Dependency-free validation subset

From `pstack-codex/skills/statechart/scripts`, the following subset exercises parsing, graph/proof transformations, output semantics, and runtime import boundaries without Java, Lean, Bun, npm downloads, or GitHub access:

```sh
node --test test/messages.test.ts test/pipeline.test.ts test/lean-deps.test.ts test/lean-steps.test.ts test/lean-view.test.ts
```

Use the port copy, not the original. These tests import the reviewed pure modules; `pipeline.test.ts` additionally spawns Node to inspect import graphs. Test results belong in the port's validation report; this audit itself does not claim they passed.

Shell syntax checks can use `bash -n` for both `.sh` helpers and `sh -n` for the statechart launcher. Installer tests should use temporary project/user roots and must verify dry-run behavior, idempotence, preservation of unrelated files, and refusal to overwrite conflicts. The installer is new port code and is reviewed separately before execution.

## Limits

No live GitHub operation, toolchain installation, renderer dependency installation, or global installation was performed by this review. External binaries and package lifecycle scripts are outside the bundled-source review. Re-review changed scripts before running them; the original file hashes do not attest to later port edits.
