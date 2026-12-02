import importlib.util
from pathlib import Path
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location("installer", Path(__file__).resolve().parents[1] / "scripts/install.py")
installer = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(installer)


class InstallTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.package = self.root / "package"
        for name, body in {
            "skills/demo/SKILL.md": "---\nname: demo\ndescription: Demo\n---\n",
            "skills/demo/references/detail.md": "detail",
            "agents/worker.md": "role",
            "docs/guide.md": "guide",
            "automations/manual.md": "manual",
            "LICENSE": "license",
            "CHANGELOG.md": "changes",
            "README.md": "readme",
            "source-manifest.json": "{}",
        }.items():
            path = self.package / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body)
        self.target = self.root / "project/.agents"

    def test_dry_run_does_not_create_destination(self):
        self.assertEqual(len(installer.install(self.package, self.target)), 10)
        self.assertFalse(self.target.exists())

    def test_install_preserves_content_and_is_idempotent(self):
        installer.install(self.package, self.target, True)
        for source, destination in installer.payload(self.package, self.target):
            self.assertEqual(source.read_bytes(), destination.read_bytes())
        self.assertEqual(installer.install(self.package, self.target, True), [])

    def test_conflict_preflight_writes_nothing(self):
        conflict = self.target / "pstack-codex/LICENSE"
        conflict.parent.mkdir(parents=True)
        conflict.write_text("local changes")
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            installer.install(self.package, self.target, True)
        self.assertFalse((self.target / "skills").exists())
        self.assertEqual(conflict.read_text(), "local changes")

    def test_destination_symlink_rejected(self):
        outside = self.root / "outside"
        outside.mkdir()
        self.target.parent.mkdir()
        self.target.symlink_to(outside, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "symlink"):
            installer.install(self.package, self.target, True)
        self.assertEqual(list(outside.iterdir()), [])

    def test_source_symlink_rejected(self):
        (self.package / "skills/demo/link").symlink_to(self.package / "LICENSE")
        with self.assertRaisesRegex(ValueError, "symlink"):
            installer.install(self.package, self.target, True)
        self.assertFalse(self.target.exists())

    def test_overlap_rejected(self):
        for target in (self.package, self.package / "nested", self.root):
            with self.assertRaisesRegex(ValueError, "overlap"):
                installer.install(self.package, target, True)

    def test_unrelated_files_preserved(self):
        unrelated = self.target / "skills/local/SKILL.md"
        unrelated.parent.mkdir(parents=True)
        unrelated.write_text("mine")
        installer.install(self.package, self.target, True)
        self.assertEqual(unrelated.read_text(), "mine")

    def test_parent_file_rejected(self):
        self.target.mkdir(parents=True)
        (self.target / "skills").write_text("not a directory")
        with self.assertRaisesRegex(ValueError, "not a directory"):
            installer.install(self.package, self.target, True)

    def test_links_follow_installed_layout(self):
        (self.package / "skills/demo/SKILL.md").write_text("[guide](../../docs/guide.md#usage)")
        (self.package / "README.md").write_text("[skill](skills/demo/SKILL.md)")
        installer.install(self.package, self.target, True)
        self.assertEqual((self.target / "skills/demo/SKILL.md").read_text(), "[guide](../../pstack-codex/docs/guide.md#usage)")
        self.assertEqual((self.target / "pstack-codex/README.md").read_text(), "[skill](../skills/demo/SKILL.md)")

    def test_native_agent_installed_without_config_edits(self):
        (self.package / "agents/worker.toml").write_text('name = "worker"\n')
        config = self.target.parent / ".codex/config.toml"
        config.parent.mkdir(parents=True)
        config.write_text("# user configuration")
        installer.install(self.package, self.target, True)
        self.assertEqual((config.parent / "agents/worker.toml").read_text(), 'name = "worker"\n')
        self.assertEqual(config.read_text(), "# user configuration")

    def test_default_mode_is_eco(self):
        installer.install(self.package, self.target, True)
        self.assertIn('"mode": "eco"', (self.target / "pstack-codex/execution.json").read_text())

    def test_selected_mode_and_user_edits_preserved(self):
        installer.install(self.package, self.target, True, "max")
        config = self.target / "pstack-codex/execution.json"
        config.write_text('{"mode":"standard","note":"local"}')
        self.assertEqual(installer.install(self.package, self.target, True), [])
        self.assertEqual(config.read_text(), '{"mode":"standard","note":"local"}')
        with self.assertRaisesRegex(ValueError, "already configured"):
            installer.install(self.package, self.target, True, "eco")

    def test_invalid_mode_does_not_write(self):
        with self.assertRaisesRegex(ValueError, "Mode must"):
            installer.install(self.package, self.target, True, "turbo")
        self.assertFalse(self.target.exists())

    def test_generated_and_private_files_are_not_installed(self):
        for name in ("node_modules/pkg/index.js", "__pycache__/demo.pyc", ".env", ".env.local", "debug.log"):
            path = self.package / "skills/demo" / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("not distributable")
        installer.install(self.package, self.target, True)
        for name in ("node_modules", "__pycache__", ".env", ".env.local", "debug.log"):
            self.assertFalse((self.target / "skills/demo" / name).exists())

    def test_section_symlink_rejected(self):
        (self.package / "assets").symlink_to(self.package / "docs", target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "symlink"):
            installer.install(self.package, self.target, True)
        self.assertFalse(self.target.exists())

    def test_native_agent_conflict_preflights_before_skills(self):
        (self.package / "agents/worker.toml").write_text('name = "worker"\n')
        conflict = self.target.parent / ".codex/agents/worker.toml"
        conflict.parent.mkdir(parents=True)
        conflict.write_text("user agent")
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            installer.install(self.package, self.target, True)
        self.assertFalse(self.target.exists())
        self.assertEqual(conflict.read_text(), "user agent")


if __name__ == "__main__":
    unittest.main()
