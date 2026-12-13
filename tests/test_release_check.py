import contextlib
import io
from pathlib import Path
import tempfile
import unittest

from release_check import inspect, main

class ReleaseCheckTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "pyproject.toml").write_text('[project]\nversion = "1.2.3"\n')
        (self.root / "CHANGELOG.md").write_text(
            '## [Unreleased]\n\n## [1.2.3] - 2026-12-14\n\n- Test entry\n\n## 1.2.2\n'
        )

    def test_current_release_ignores_unreleased(self):
        self.assertEqual(inspect(self.root, "v1.2.3"), ("1.2.3", []))

    def test_wrong_release_tag(self):
        self.assertIn("Requested release", inspect(self.root, "v2.0.0")[1][0])

    def test_missing_changelog(self):
        (self.root / "CHANGELOG.md").unlink()
        self.assertIn("Cannot read CHANGELOG.md", inspect(self.root)[1][0])

    def test_reject_dynamic_version(self):
        (self.root / "pyproject.toml").write_text('[project]\ndynamic = ["version"]\n')
        self.assertIsNone(inspect(self.root)[0])

    def test_wrong_latest_changelog(self):
        (self.root / "CHANGELOG.md").write_text("## 1.2.2\n\n## 1.2.3\n")
        self.assertIn("found 1.2.2", inspect(self.root)[1][0])

    def test_duplicate_headings(self):
        (self.root / "CHANGELOG.md").write_text("## 1.2.3\n\n## [1.2.3]\n")
        self.assertIn("duplicate", inspect(self.root)[1][0])

    def test_ignore_fenced_headings(self):
        (self.root / "CHANGELOG.md").write_text("~~~md\n## 9.9.9\n~~~\n\n## 1.2.3\n")
        self.assertEqual(inspect(self.root)[1], [])

    def test_no_tests_error_when_explicit(self):
        (self.root / "tests").mkdir()
        with contextlib.redirect_stderr(io.StringIO()) as output:
            self.assertEqual(main(["--root", str(self.root), "--test-dir", "tests"]), 1)
        self.assertIn("contain test*.py", output.getvalue())

if __name__ == "__main__":
    unittest.main()
