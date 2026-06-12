import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class CourseStructureTests(unittest.TestCase):
    def test_calendar_has_all_45_days_once(self):
        text = (ROOT / "course" / "45-day-calendar.md").read_text()
        days = [int(value) for value in re.findall(r"^### Day (\d+):", text, re.MULTILINE)]
        self.assertEqual(days, list(range(1, 46)))

    def test_textbook_has_build_measure_explain(self):
        chapters = sorted((ROOT / "textbook").glob("*.md"))
        self.assertEqual(len(chapters), 12)
        for chapter in chapters:
            text = chapter.read_text()
            self.assertIn("## Core Question", text, chapter)
            self.assertIn("## Build / Measure / Explain", text, chapter)

    def test_required_project_files_exist(self):
        required = [
            "projects/rv32i-emulator/rv32i/machine.py",
            "projects/rv32i-emulator/tests/test_machine.py",
            "projects/rv32i-pipeline-cpu/model.py",
            "projects/rv32i-pipeline-cpu/docs/design-contract.md",
            "projects/architecture-dossier/REPORT-TEMPLATE.md",
        ]
        for relative in required:
            self.assertTrue((ROOT / relative).is_file(), relative)


if __name__ == "__main__":
    unittest.main()

