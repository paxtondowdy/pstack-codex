# Changelog

## v0.1.0-alpha — unreleased

First public alpha candidate of the independent Codex port of Lauren Tan
(poteto)'s pstack. The original MIT license and copyright notice are retained.

- Port 59 engineering skills, 22 playbooks, two agent roles, and manual Benny
  workflows to Codex conventions; retain supporting helpers and replay fixtures.
- Default to Eco execution, with explicit Standard and Max workflow choices.
- Provide project-local or explicit user-wide installation, with preview by
  default, conflict preflight, symlink refusal, and no dependency installation.
- Record newly installed files in an ownership receipt. Add dry-run-first
  uninstall that preserves unrelated, pre-existing, modified, and unsafe files.
- Exclude dependency caches, bytecode, environment files, and logs from install;
  include supporting assets and release notes.
- Add install/uninstall safety tests and clarify setup, usage, limitations,
  attribution, benchmark evidence, and release audit findings.
- Omit Cursor plugin metadata: native skill folders and Codex role definitions
  are the integration used by this port.

Alpha limitations: fresh-client discovery remains unverified; external toolchain
and service integrations are not covered by offline tests. No automated upgrade
or legacy-install removal is supplied. Benchmark evidence does not establish an
advantage over baseline Codex. See docs/TESTING.md and docs/BENCHMARKS.md.
