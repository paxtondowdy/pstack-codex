# Validation

Release review on 2026-12-02 used the port and temporary installation directories.
No global install or dependency installation was performed. Inherited scripts
were reviewed in the earlier [script audit](SCRIPT-AUDIT.md).

## Passed for this candidate

- 33 Python standard-library tests: installation preview, conflict preflight,
  idempotence, mode preservation, symlink/overlap refusal, generated/private-file
  exclusions, ownership receipts, uninstall preview, removal and reinstallation,
  preservation of unrelated/pre-existing/modified files and permissions,
  missing-file handling, malformed/escaping receipts, native roles, relative
  links, decision-log sanitization, and upstream integrity.
- 49 dependency-free Node statechart tests: parsing, graph/proof transformations,
  trust markers, view constraints, and import boundaries.
- Shell syntax checks for both shell helpers and the statechart launcher.
- Original supplied pstack snapshot: all 642 files match the provenance manifest;
  the MIT license is byte-identical. Without that separate checkout, this one
  integrity test skips; the rest of the suite remains standalone.
- Inventory benchmark snapshot: both conditions pass 7 public and 6 evaluator
  tests. This is separate from package validation; see [benchmarks](BENCHMARKS.md).

From this repository root:

```sh
python3 -B -m unittest discover -s tests -v
bash -n skills/show-me-your-work/scripts/log.sh
bash -n skills/poteto-mode/scripts/worktree-audit.sh
sh -n skills/statechart/scripts/statechart
```

From `skills/statechart/scripts`:

```sh
node --test test/messages.test.ts test/pipeline.test.ts test/lean-deps.test.ts test/lean-steps.test.ts test/lean-view.test.ts
```

The release check used Python 3.9.6 and Node 24.15.0 on macOS. Python tests
require only the standard library and Bash. Native role tests check TOML string
fields against Markdown prompts; they do not launch a fresh Codex client.
The previous port review also reported native skill frontmatter validation for
59 engineering skills and three Benny workflows; that external validator was
not rerun for this release's installer/documentation changes.

## Not exercised

Fresh-client skill discovery and custom-agent registration remain a release
smoke-test gate. Install into a disposable project, start a new Codex session,
verify `$poteto-help` / `$poteto-mode` discovery and supported custom-role loading,
then preview and apply uninstall and verify unrelated project files remain.
This task did not install the port into its own skill catalog.

The complete upstream suite was not run. Bun/watch-pr tests and typecheck, live
GitHub, browser/video, Java/TLC, Lean, and scheduler integration were not exercised.
Renderer tests retain upstream `npm install` behavior and are excluded from the
offline commands. Review their dependencies before running them. Windows has not
been tested. No claim is made that unavailable integrations passed.

Install/uninstall are not transactions and assume no concurrent destination
mutation. Uninstall intentionally leaves directories and modified/untracked
files; legacy installs without receipts need manual cleanup. See the
[release audit](RELEASE-AUDIT.md) for the safety boundary.
