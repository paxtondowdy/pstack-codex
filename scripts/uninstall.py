#!/usr/bin/env python3
"""Remove only receipt-owned, unchanged pstack-codex files. Dry run by default."""
import argparse
import os
from pathlib import Path
from ownership import RECEIPT, check_path, fingerprint, read_receipt, write_receipt


def uninstall(target, apply=False):
    target = Path(os.path.abspath(target))
    if target.name != '.agents':
        raise ValueError('Installation target must be named .agents')
    root = target.parent
    owned = read_receipt(root)
    if not (root / RECEIPT).exists():
        raise ValueError('No ownership receipt; preserving all files. Legacy installs require manual review.')
    remove, preserve, missing = [], [], []
    for name, stamp in owned.items():
        path = root / name
        try:
            check_path(path)
        except ValueError:
            preserve.append(name)
            continue
        if not path.exists():
            missing.append(name)
        elif path.is_file() and fingerprint(path) == stamp:
            remove.append(name)
        else:
            preserve.append(name)
    if apply:
        remaining = dict(owned)
        for name in missing:
            remaining.pop(name)
        try:
            for name in remove:
                path = root / name
                check_path(path)
                if not path.is_file() or fingerprint(path) != owned[name]:
                    raise ValueError('File changed during uninstall; preserved: ' + name)
                path.unlink()
                remaining.pop(name)
        finally:
            if remaining:
                write_receipt(root, remaining)
            else:
                (root / RECEIPT).unlink()
    return remove, preserve


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument('--project', type=Path, help='Project root')
    scope.add_argument('--user', action='store_true', help='User-wide ~/.agents')
    parser.add_argument('--apply', action='store_true', help='Remove unchanged owned files')
    args = parser.parse_args()
    target = (args.project.absolute() if args.project else Path.home()) / '.agents'
    try:
        remove, preserve = uninstall(target, args.apply)
    except (OSError, ValueError) as error:
        parser.exit(1, str(error) + '\n')
    for name in remove:
        print(('Removed: ' if args.apply else 'Would remove: ') + name)
    for name in preserve:
        print('Preserved (modified or unsafe): ' + name)
    print(f'{len(remove)} removable files; {len(preserve)} preserved owned files. Untracked files and directories are preserved.')
    if not args.apply:
        print('Dry run: no files changed. Rerun with --apply to uninstall.')


if __name__ == '__main__':
    main()
