import importlib.util
import json
from pathlib import Path
import subprocess
import sys

import unittest
import test_install
installer = test_install.installer
from ownership import RECEIPT

SPEC = importlib.util.spec_from_file_location('uninstaller', Path(__file__).resolve().parents[1] / 'scripts/uninstall.py')
uninstaller = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(uninstaller)


class UninstallTests(unittest.TestCase):
    setUp = test_install.InstallTests.setUp

    def receipt(self):
        return self.target.parent / RECEIPT

    def snapshot(self):
        return {str(p.relative_to(self.root)): p.read_bytes() for p in self.root.rglob('*') if p.is_file()}

    def test_uninstall_dry_run_and_round_trip(self):
        (self.package / 'agents/worker.toml').write_text('name = "worker"\n')
        installer.install(self.package, self.target, True)
        before = self.snapshot()
        remove, preserve = uninstaller.uninstall(self.target)
        self.assertTrue(remove)
        self.assertFalse(preserve)
        self.assertEqual(self.snapshot(), before)
        uninstaller.uninstall(self.target, True)
        self.assertFalse(self.receipt().exists())
        self.assertFalse(any(p.is_file() for p in self.target.parent.rglob('*')))
        installer.install(self.package, self.target, True)
        self.assertTrue(self.receipt().exists())

    def test_modified_and_unrelated_files_survive_repeat_install(self):
        installer.install(self.package, self.target, True)
        config = self.target / 'pstack-codex/execution.json'
        config.write_text('{"mode":"max"}')
        installer.install(self.package, self.target, True)
        edited = self.target / 'skills/demo/SKILL.md'
        edited.write_text('user edit')
        unrelated = self.target / 'skills/demo/personal.txt'
        unrelated.write_text('mine')
        uninstaller.uninstall(self.target, True)
        self.assertEqual(edited.read_text(), 'user edit')
        self.assertEqual(config.read_text(), '{"mode":"max"}')
        self.assertEqual(unrelated.read_text(), 'mine')
        self.assertEqual(uninstaller.uninstall(self.target)[0], [])

    def test_identical_preexisting_file_is_not_adopted(self):
        path = self.target / 'skills/demo/SKILL.md'
        path.parent.mkdir(parents=True)
        path.write_bytes((self.package / 'skills/demo/SKILL.md').read_bytes())
        installer.install(self.package, self.target, True)
        installer.install(self.package, self.target, True)
        uninstaller.uninstall(self.target, True)
        self.assertTrue(path.is_file())

    def test_missing_receipt_preserves_legacy_install(self):
        installer.install(self.package, self.target, True)
        self.receipt().unlink()
        before = self.snapshot()
        with self.assertRaisesRegex(ValueError, 'No ownership receipt'):
            uninstaller.uninstall(self.target, True)
        self.assertEqual(self.snapshot(), before)

    def test_missing_owned_file_is_harmless(self):
        installer.install(self.package, self.target, True)
        (self.target / 'skills/demo/SKILL.md').unlink()
        uninstaller.uninstall(self.target, True)
        self.assertFalse(self.receipt().exists())

    def test_changed_permissions_are_preserved(self):
        installer.install(self.package, self.target, True)
        path = self.target / 'skills/demo/SKILL.md'
        path.chmod(0o700)
        uninstaller.uninstall(self.target, True)
        self.assertTrue(path.exists())

    def test_symlink_file_and_parent_are_preserved(self):
        for parent in (False, True):
            with self.subTest(parent=parent):
                installer.install(self.package, self.target, True)
                path = self.target / ('skills/demo' if parent else 'skills/demo/SKILL.md')
                saved = path.with_name(path.name + '-saved')
                path.rename(saved)
                path.symlink_to(saved, target_is_directory=parent)
                before = {p.name: p.read_bytes() for p in saved.rglob('*') if p.is_file()} if parent else saved.read_bytes()
                _, preserved = uninstaller.uninstall(self.target, True)
                self.assertTrue(preserved)
                self.assertTrue(path.is_symlink())
                after = {p.name: p.read_bytes() for p in saved.rglob('*') if p.is_file()} if parent else saved.read_bytes()
                self.assertEqual(before, after)
                path.unlink()
                saved.rename(path)
                uninstaller.uninstall(self.target, True)

    def test_receipt_symlink_rejected_without_writes(self):
        installer.install(self.package, self.target, True)
        saved = self.root / 'receipt.json'
        self.receipt().rename(saved)
        self.receipt().symlink_to(saved)
        before = self.snapshot()
        for operation in (lambda: installer.install(self.package, self.target, True), lambda: uninstaller.uninstall(self.target, True)):
            with self.assertRaisesRegex(ValueError, 'symlink'):
                operation()
        self.assertEqual(self.snapshot(), before)

    def test_malformed_or_escaping_receipt_fails_before_deletion(self):
        installer.install(self.package, self.target, True)
        valid = json.loads(self.receipt().read_text())
        for name in ('../outside', '/tmp/outside', '.agents/skills/../../outside', '.codex/config.toml', RECEIPT, '.agents//skills/demo'):
            invalid = json.loads(json.dumps(valid))
            invalid['files'][name] = next(iter(valid['files'].values()))
            self.receipt().write_text(json.dumps(invalid))
            before = self.snapshot()
            with self.assertRaises(ValueError):
                uninstaller.uninstall(self.target, True)
            self.assertEqual(self.snapshot(), before)
        self.receipt().write_text('{broken')
        with self.assertRaises(ValueError):
            installer.install(self.package, self.target, True)

    def test_cli_defaults_to_dry_run(self):
        installer.install(self.package, self.target, True)
        before = self.snapshot()
        result = subprocess.run([sys.executable, '-B', str(Path(uninstaller.__file__)), '--project', str(self.target.parent)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Dry run', result.stdout)
        self.assertEqual(self.snapshot(), before)
