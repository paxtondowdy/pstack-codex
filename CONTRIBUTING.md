# Contributing to Pstack Codex

Contributions, bug reports, and suggestions are welcome.

Pstack Codex is an independent, unofficial port of pstack
for OpenAI Codex.

## Getting started

1. Fork the repository.
2. Clone your fork.
3. Create a branch for your changes.
4. Make and test your changes.
5. Submit a pull request.

## Development guidelines

- Keep changes focused and documented.
- Preserve upstream attribution and licensing.
- Avoid unnecessary dependencies.
- Preserve installer and uninstaller safety guarantees.
- Never include credentials or personal information.
- Add regression tests when fixing bugs.

## Testing

Run the Python test suite:

    python3 -B -m unittest discover -s tests -v

See docs/TESTING.md for additional validation commands.

All applicable CI checks should pass before merging.

## Pull requests

Explain what changed, why it changed, and how it was tested.
Disclose any limitations or untested behavior.

By contributing, you agree that your contributions are
licensed under the project's MIT License.
