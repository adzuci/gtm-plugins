import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate  # noqa: E402

SKILL = "plugins/industrial-gtm/skills/enrichment-plan/SKILL.md"


class RepositoryTest(unittest.TestCase):
    def test_repository_is_clean(self):
        self.assertEqual(validate.validate(ROOT), [])


class BrokenCopyTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.copy = self.tmp / "repo"
        shutil.copytree(ROOT, self.copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def problems(self):
        return "\n".join(validate.validate(self.copy))

    def test_copy_starts_clean(self):
        self.assertEqual(self.problems(), "")

    def test_invalid_json_is_reported(self):
        (self.copy / "plugins/industrial-gtm/sample-data/segments.json").write_text("{")
        self.assertIn("invalid JSON", self.problems())

    def test_missing_frontmatter_is_reported(self):
        (self.copy / SKILL).write_text("# No frontmatter\n")
        self.assertIn("frontmatter missing", self.problems())

    def test_missing_stop_conditions_is_reported(self):
        path = self.copy / SKILL
        path.write_text(path.read_text().replace("## Stop conditions", "## Notes"))
        self.assertIn("missing section ## Stop conditions", self.problems())

    def test_platform_name_in_text_is_reported(self):
        path = self.copy / "AGENTS.md"
        path.write_text(path.read_text() + "\nSearch " + validate.WORD.title() + " first.\n")
        self.assertIn("platform name outside the notice", self.problems())

    def test_platform_name_in_path_is_reported(self):
        (self.copy / "docs" / (validate.WORD + "-notes.md")).write_text("notes\n")
        self.assertIn("path contains the platform name", self.problems())

    def test_readme_must_open_with_notice(self):
        path = self.copy / "README.md"
        path.write_text("# GTM Plugins\n\n" + path.read_text())
        self.assertIn("first line must be the unofficial notice", self.problems())

    def test_broken_page_link_is_reported(self):
        path = self.copy / "index.html"
        path.write_text(path.read_text().replace("gtm-page/index.html", "missing/index.html"))
        self.assertIn("broken link", self.problems())

    def test_real_looking_domain_is_reported(self):
        path = self.copy / "plugins/industrial-gtm/sample-data/accounts.json"
        path.write_text(path.read_text().replace("northwind-diagnostics.example", "northwind-diagnostics.com"))
        self.assertIn("needs a .example domain", self.problems())


if __name__ == "__main__":
    unittest.main()
