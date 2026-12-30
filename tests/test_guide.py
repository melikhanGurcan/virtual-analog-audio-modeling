# SPDX-License-Identifier: BSD-3-Clause
"""Check the reading map and references without contacting any website."""
from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://xmastering.com/textbook/virtual-analog-audio-modeling/"


class Companion(unittest.TestCase):
    def test_chapter_numbers_and_destinations(self):
        overview = (ROOT / "README.md").read_text(encoding="utf-8")
        entries = re.findall(r"^- \[(\d\d) · ([^\]]+)\]\(([^)]+)\)", overview, re.M)
        self.assertEqual([n for n, _, _ in entries], [f"{n:02d}" for n in range(1, 37)])
        self.assertEqual(len({url for _, _, url in entries}), 36)
        bib = (ROOT / "references/chapters.bib").read_text(encoding="utf-8")
        sections = bib.strip().split("\n\n")
        self.assertEqual(len(sections), len(entries))
        guide = (ROOT / "chapters/README.md").read_text(encoding="utf-8")
        for (n, title, url), section in zip(entries, sections, strict=True):
            with self.subTest(chapter=n):
                self.assertTrue(url.startswith(BASE))
                self.assertIn("@inbook{gurcan2026vaam" + n + ",", section)
                self.assertIn("{" + title + "}", section)
                self.assertIn("{" + url + "}", section)
                self.assertIn("(" + url + "#", guide)

    def test_local_reading_links(self):
        for page in ROOT.rglob("*.md"):
            if any(part.startswith(".") for part in page.relative_to(ROOT).parts):
                continue
            for url in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
                if url.startswith("https://"):
                    continue
                target = (page.parent / url.split("#", 1)[0]).resolve()
                self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), url)

    def test_notebooks_have_clean_cells(self):
        files = sorted((ROOT / "notebooks").glob("*.ipynb"))
        self.assertEqual(len(files), 2)
        for path in files:
            notebook = json.loads(path.read_text(encoding="utf-8"))
            cells = notebook["cells"]
            self.assertEqual(len({c["id"] for c in cells}), len(cells))
            for cell in cells:
                if cell["cell_type"] == "code":
                    self.assertEqual(cell["outputs"], [])
                    self.assertIsNone(cell["execution_count"])
                    compile("".join(cell["source"]), path.name, "exec")


if __name__ == "__main__":
    unittest.main()
