"""Conservative ownership receipts shared by install and uninstall."""
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import tempfile

RECEIPT = '.agents/pstack-codex/install-receipt.json'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_path(path):
    for component in (path, *path.parents):
        if component.is_symlink():
            raise ValueError('Refusing symlink destination: ' + str(component))
        if component != path and component.exists() and not component.is_dir():
            raise ValueError('Destination parent is not a directory: ' + str(component))


def read_receipt(root):
    path = root / RECEIPT
    check_path(path)
    if not path.exists():
        return {}
    data = json.loads(path.read_text())
    if not isinstance(data, dict) or set(data) != {'version', 'files'} or data['version'] != 1 or not isinstance(data['files'], dict):
        raise ValueError('Invalid ownership receipt')
    for name, stamp in data['files'].items():
        parts = PurePosixPath(name).parts
        allowed = (len(parts) >= 3 and parts[:2] in (('.agents', 'skills'), ('.agents', 'pstack-codex'))) or (len(parts) == 3 and parts[:2] == ('.codex', 'agents') and name.endswith('.toml'))
        if not allowed or '..' in parts or '\\' in name or PurePosixPath(name).as_posix() != name or name == RECEIPT:
            raise ValueError('Unsafe ownership receipt path: ' + name)
        if not isinstance(stamp, dict) or set(stamp) != {'sha256', 'mode'} or not isinstance(stamp['sha256'], str) or not re.fullmatch('[0-9a-f]{64}', stamp['sha256']) or type(stamp['mode']) is not int or not 0 <= stamp['mode'] <= 0o7777:
            raise ValueError('Invalid ownership receipt fingerprint: ' + name)
    return data['files']


def fingerprint(path):
    return {'sha256': digest(path), 'mode': path.stat().st_mode & 0o7777}


def write_receipt(root, files):
    path = root / RECEIPT
    check_path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix='.receipt-', dir=path.parent)
    try:
        with os.fdopen(fd, 'w') as output:
            json.dump({'version': 1, 'files': files}, output, indent=2, sort_keys=True)
            output.write('\n')
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
