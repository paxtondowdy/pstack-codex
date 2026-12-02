import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("installer", ROOT / "scripts/install.py")
installer = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(installer)


class PackageTests(unittest.TestCase):
    def test_native_role_definitions_match_prompts(self):
        for role in (ROOT / "agents").glob("*.toml"):
            fields = {}
            for line in role.read_text().splitlines():
                key, value = line.split(" = ", 1)
                fields[key] = json.loads(value)
            self.assertEqual(set(fields), {"name", "description", "developer_instructions"})
            self.assertEqual(fields["name"], role.stem)
            markdown = role.with_suffix(".md").read_text()
            body = markdown.split("---", 2)[2].strip()
            self.assertEqual(fields["developer_instructions"].strip(), body)

    def test_original_source_unchanged(self):
        source = ROOT.parent / "pstack"
        if not source.exists():
            self.skipTest("Original source checkout is not present")
        actual = {str(p.relative_to(source)): hashlib.sha256(p.read_bytes()).hexdigest()
                  for p in source.rglob("*") if p.is_file()}
        self.assertEqual(actual, json.loads((ROOT / "source-manifest.json").read_text()))
        self.assertEqual((ROOT / "LICENSE").read_bytes(), (source / "LICENSE").read_bytes())

    def test_license_matches_upstream_manifest_without_source_checkout(self):
        manifest = json.loads((ROOT / "source-manifest.json").read_text())
        self.assertEqual(hashlib.sha256((ROOT / "LICENSE").read_bytes()).hexdigest(), manifest["LICENSE"])
        self.assertIn("Copyright (c) 2026 Lauren Tan", (ROOT / "LICENSE").read_text())

    def test_engineering_inventory_preserved(self):
        paths = json.loads((ROOT / "source-manifest.json").read_text())
        for name in paths:
            if name.startswith(("skills/", "agents/", "automations/", "assets/")):
                self.assertTrue((ROOT / name).is_file(), name)
        self.assertEqual(len(list((ROOT / "skills").glob("*/SKILL.md"))), 59)
        self.assertEqual(len(list((ROOT / "skills/poteto-mode/playbooks").glob("*.md"))), 22)

    def test_full_install_and_relative_links(self):
        with tempfile.TemporaryDirectory() as scratch:
            target = Path(scratch).resolve() / "project/.agents"
            installer.install(ROOT, target, True)
            self.assertEqual(installer.install(ROOT, target, True), [])
            self.assertEqual(len(list((target / "skills").glob("*/SKILL.md"))), 59)
            for name in ("poteto-agent", "comment-sicko"):
                self.assertTrue((target.parent / (".codex/agents/" + name + ".toml")).is_file())
            for doc in target.rglob("*.md"):
                for link in re.findall(r"\]\(([^\s)]+)\)", doc.read_text()):
                    path = link.split("#")[0]
                    if path and ":" not in path and not path.startswith("/"):
                        self.assertTrue((doc.parent / path).exists(), str(doc) + ": " + path)

    def test_full_package_uninstall_preserves_unrelated_config(self):
        with tempfile.TemporaryDirectory() as scratch:
            project = Path(scratch).resolve()
            config = project / ".codex/config.toml"
            config.parent.mkdir()
            config.write_text("# personal settings")
            target = project / ".agents"
            installer.install(ROOT, target, True)
            import sys
            result = subprocess.run([sys.executable, "-B", str(ROOT / "scripts/uninstall.py"), "--project", str(project), "--apply"], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual([p for p in project.rglob("*") if p.is_file()], [config])
            self.assertEqual(config.read_text(), "# personal settings")

    def test_decision_log_preserves_rows_and_sanitizes_cells(self):
        script = ROOT / "skills/show-me-your-work/scripts/log.sh"
        with tempfile.TemporaryDirectory() as scratch:
            output = Path(scratch) / "nested/decisions.tsv"
            args = ["bash", str(script), str(output), "phase", "=formula", "why\nnew", "a\tb", "@result"]
            subprocess.run(args, check=True)
            subprocess.run(args, check=True)
            rows = [line.split("\t") for line in output.read_text().splitlines()]
            self.assertEqual(len(rows), 3)
            self.assertTrue(all(len(row) == 6 for row in rows))
            self.assertEqual(rows[1][1:], ["phase", "'=formula", "why new", "a b", "'@result"])


if __name__ == "__main__":
    unittest.main()
