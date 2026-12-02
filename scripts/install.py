#!/usr/bin/env python3
"""Copy pstack-codex into native skill discovery, without overwriting local edits."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ownership import check_path, fingerprint, read_receipt, write_receipt

PACKAGE = Path(__file__).resolve().parents[1]
EXCLUDED_DIRS = {"node_modules", "__pycache__", ".git", ".venv", "venv", ".pytest_cache", ".mypy_cache", ".ruff_cache", ".cache"}


def excluded(path):
    return bool(EXCLUDED_DIRS.intersection(path.parts)) or path.name in {".DS_Store", ".env"} or path.name.startswith(".env.") or path.suffix in {".pyc", ".pyo", ".log"}


def payload(package, target):
    for section in ("skills", "agents", "docs", "automations", "assets"):
        if (package / section).is_symlink():
            raise ValueError("Source symlinks are not supported: " + str(package / section))
        for source in sorted((package / section).rglob("*")):
            if excluded(source.relative_to(package)):
                continue
            if source.is_symlink():
                raise ValueError("Source symlinks are not supported: " + str(source))
            if source.is_file() and "__pycache__" not in source.parts:
                relative = source.relative_to(package)
                if section == "skills":
                    destination = target / relative
                else:
                    destination = target / "pstack-codex" / relative
                yield source, destination
                if section == "agents" and source.suffix == ".toml":
                    yield source, target.parent / ".codex" / "agents" / source.name
    for name in ("LICENSE", "README.md", "CHANGELOG.md", "source-manifest.json"):
        yield package / name, target / "pstack-codex" / name


def content(source, destination, locations):
    data = source.read_bytes()
    if source.suffix != ".md":
        return data

    def relocate(match):
        link = match.group(1)
        path, marker, anchor = link.partition("#")
        if not path or ":" in path or path.startswith("/"):
            return match.group(0)
        mapped = locations.get((source.parent / path).resolve())
        if mapped is None:
            return match.group(0)
        relative = Path(os.path.relpath(mapped, destination.parent)).as_posix()
        return "](" + relative + (marker + anchor if marker else "") + ")"

    return re.sub(r"\]\(([^\s)]+)\)", relocate, data.decode("utf-8")).encode("utf-8")


def plan(package, target):
    package = package.resolve()
    target = Path(os.path.abspath(target))
    if target == package or package in target.parents or target in package.parents:
        raise ValueError("Installation target must not overlap the package")
    changes = []
    files = list(payload(package, target))
    locations = {source.resolve(): destination for source, destination in files}
    for source, destination in files:
        source_dir, destination_dir = source.parent, destination.parent
        while source_dir != package:
            locations.setdefault(source_dir.resolve(), destination_dir)
            source_dir, destination_dir = source_dir.parent, destination_dir.parent
    for source, destination in files:
        if not source.is_file() or source.is_symlink():
            raise ValueError("Missing or unsafe package file: " + str(source))
        for component in (destination, *destination.parents):
            if component.is_symlink():
                raise ValueError("Refusing symlink destination: " + str(component))
            if component != destination and component.exists() and not component.is_dir():
                raise ValueError("Destination parent is not a directory: " + str(component))
        data = content(source, destination, locations)
        if destination.exists():
            if not destination.is_file() or data != destination.read_bytes():
                raise ValueError("Conflicting file; preserve/reconcile it first: " + str(destination))
        else:
            changes.append((source, destination, data))
    return changes


def install(package, target, apply=False, mode=None):
    target = Path(os.path.abspath(target))
    changes = plan(package, target)
    if target.name != ".agents":
        raise ValueError("Installation target must be named .agents")
    root = target.parent
    owned = read_receipt(root)
    if mode is not None and mode not in ("eco", "standard", "max"):
        raise ValueError("Mode must be eco, standard, or max")
    config = Path(os.path.abspath(target)) / "pstack-codex/execution.json"
    if config.is_symlink():
        raise ValueError("Refusing symlink destination: " + str(config))
    if config.exists():
        current = json.loads(config.read_text())
        if not isinstance(current, dict) or current.get("mode") not in ("eco", "standard", "max"):
            raise ValueError("Invalid existing execution config: " + str(config))
        if mode is not None and mode != current["mode"]:
            raise ValueError("Execution mode already configured; use $setup-pstack to change it: " + str(config))
    else:
        changes.append((None, config, (json.dumps({"mode": mode or "eco"}, indent=2) + "\n").encode()))
    if not apply:
        return changes
    # Record only files created by this invocation, never adopt matching files.
    # A hard interruption can leave untracked files; uninstall preserves those.
    created = False
    try:
        for source, destination, data in changes:
            check_path(destination)
            destination.parent.mkdir(parents=True, exist_ok=True)
            with destination.open("xb") as outgoing:
                outgoing.write(data)
            if source is not None:
                shutil.copymode(source, destination)
            owned[destination.relative_to(root).as_posix()] = fingerprint(destination)
            created = True
    finally:
        if created:
            write_receipt(root, owned)
    return changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--project", type=Path, help="Project root; installs into .agents")
    scope.add_argument("--user", action="store_true", help="User-wide ~/.agents (approve before applying)")
    parser.add_argument("--apply", action="store_true", help="Write files; otherwise only preview")
    parser.add_argument("--mode", choices=("eco", "standard", "max"), help="Initial execution mode (default: eco); existing configuration is preserved")
    args = parser.parse_args()
    target = (args.project.absolute() if args.project else Path.home()) / ".agents"
    try:
        changes = install(PACKAGE, target, args.apply, args.mode)
    except (OSError, ValueError) as error:
        parser.exit(1, str(error) + "\n")
    print(("Installed" if args.apply else "Would install") + " " + str(len(changes)) + " files into " + str(target))
    if not args.apply:
        print("Dry run: no files written. Review destination and rerun with --apply.")
    else:
        print("Start a new Codex session in the project and invoke $poteto-mode.")


if __name__ == "__main__":
    main()
