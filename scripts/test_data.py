"""Confirm that the data check catches the mistakes it is meant to catch."""
import shutil
import tempfile
import unittest
from pathlib import Path

from check_data import ROOT, check


class DataCheck(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        shutil.copytree(ROOT / "data", root / "data", ignore=shutil.ignore_patterns("*.png", "*.gz", "*.zip"))
        shutil.copytree(ROOT / "scripts", root / "scripts", ignore=shutil.ignore_patterns("__pycache__"))
        self.data = root / "data"
        self.table = self.data / "clean/calgary_police_spending.csv"

    def assert_finds(self, message):
        errors, _, _ = check(self.data)
        self.assertTrue(any(message in error for error in errors), errors)

    def edit(self, old, new, path=None):
        path = path or self.table
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_bytes(text.replace(old, new, 1).encode("utf-8"))

    def test_published_data_pass(self):
        self.assertEqual(check(self.data)[0], [])

    def test_unlisted_table(self):
        shutil.copy(self.table, self.data / "clean/new_table.csv")
        self.assert_finds("new_table.csv: missing from catalog.csv")

    def test_renamed_column(self):
        self.edit("gross_actual_cad", "amount")
        self.assert_finds("columns differ")

    def test_unexplained_blank(self):
        self.edit("2010,362320045,review", "2010,362320045,")
        self.assert_finds("blanks that the dictionary does not explain")

    def test_text_in_number_column(self):
        self.edit("362320045", "n/a")
        self.assert_finds("is not integer")

    def test_repeated_year(self):
        self.edit("2011,", "2010,")
        self.assert_finds("does not identify each row")

    def test_missing_row(self):
        self.edit("2010,362320045,review,1,actual\n", "")
        self.assert_finds("row count or years differ")

    def test_stray_space(self):
        self.edit(",actual", ", actual")
        self.assert_finds("starts or ends with a space")

    def test_windows_line_endings(self):
        self.table.write_bytes(self.table.read_bytes().replace(b"\n", b"\r\n"))
        self.assert_finds("Windows line endings")

    def test_missing_source_record(self):
        (self.data / "metadata/calgary_spending_sources.json").unlink()
        self.assert_finds("calgary_spending_sources.json does not exist")


if __name__ == "__main__":
    unittest.main()
