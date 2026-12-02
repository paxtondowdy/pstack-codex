# v0.1.0-alpha release audit

Reviewed on 2026-12-02. This report covers the source distribution and installer
payload, not a published artifact. No global installation, dependency download,
commit, push, or publication was performed.

## Attribution and license

The supplied upstream `.cursor-plugin/plugin.json` identifies Lauren Tan as
author, pstack `0.15.49`, and MIT licensing. The upstream README identifies the
author as poteto. This port's README now names Lauren Tan (poteto) explicitly,
links upstream, and states that the port is independent and not endorsed.
The complete `LICENSE`, including `Copyright (c) 2026 Lauren Tan`, is
byte-identical to the supplied upstream copy and is included in installation.
The upstream snapshot's 642 files still match `source-manifest.json`.
That manifest is provenance for upstream, not a checksum manifest for this port.

## Cursor metadata

The port's `.cursor-plugin` directory was empty. No installer or runtime code
in the port consumes it; the installer uses `skills/` and `agents/*.toml`.
The empty directory was removed. The upstream manifest remains in the original
source and its hash remains in the provenance manifest. Importing it into this
port would advertise the upstream name/version and Cursor integration rather
than the Codex installation documented here.

## Distribution hygiene

- Scanned all 715 distribution files (including binary byte patterns) for common
  credential formats, private-key headers,
  home-directory paths, and email addresses. No actual credentials, personal
  home paths, or private email addresses were found. The email-pattern matches
  were GitHub SSH URL syntax in `watch-pr/github.ts`.
- Retained public author attribution and upstream project links intentionally.
  The seven binary files are inherited logo/guide images; their bytes match the
  upstream manifest. Image metadata was not separately decoded (no image metadata
  library was available). No newly generated screenshots or benchmark transcripts
  are distributed. This is a pattern-based local review, not a guarantee that
  every possible secret format has been detected.
- Retained statechart `.out`, `.dot`, `.mmd`, and JSON replay fixtures: these are
  test inputs/expected outputs, not disposable build products. Retained the Bun
  dependency lockfile. No dependency directories, environment files, bytecode,
  build directories, or local credentials were found in the release tree.
- Expanded `.gitignore` for Python caches, virtual environments, coverage,
  environment/key files, local Codex/agent/AWS state, audit/cache directories,
  and root build/distribution outputs. Ignore rules do not sanitize already
  tracked files; review the final archive before publication.
- Installer filtering now excludes dependency/cache directories, environment
  files, bytecode, and logs. It also copies supporting assets and CHANGELOG.

## Safety and remaining gates

Install preflights conflicts and refuses symlink destinations. Receipts record
only newly created files, with SHA-256 and permission bits. Uninstall previews
by default and removes only matching owned regular files. It validates the
whole receipt before deleting anything, rejects escaping paths, and leaves
modified, pre-existing, unrelated, or symlinked files and directories intact.
It preserves modified receipt entries for later review and does not touch
`.codex/config.toml`. No force-delete or legacy ownership guessing is provided.

Operations are not a multi-file transaction. A hard crash or failed receipt
write can leave untracked files, which require manual review. Do not run
concurrent installers/uninstallers or mutate target paths while they run;
path checks do not defend against hostile concurrent filesystem replacement.
A locally edited receipt is not cryptographically authenticated.

The remaining release gate is a fresh Codex host smoke test of project skill
discovery and custom-role loading. This was not performed or claimed. Windows,
full upstream integration tests, live external services, and toolchain workflows
remain unverified alpha limitations; see [testing](TESTING.md). Benchmark evidence
shows no advantage over baseline; see [results](BENCHMARKS.md).

No known failing offline test or unresolved credential/license finding blocks
this candidate. Actual publication is outside this task and must wait for the
fresh-host smoke check and final artifact review.
