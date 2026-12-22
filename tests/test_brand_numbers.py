# SPDX-License-Identifier: AGPL-3.0-only
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Check that the numbers drawn in the README pictures still match the repository.

The pictures hold text as outlines, so the numbers cannot be read back from them. The drawing script
writes ``assets/brand/numbers.json``; these tests compare that sheet with the files it came from, so
a change to the citation file, the licence or the set of README languages fails here until the
pictures are drawn again.

Usage
-----
    python3 -m unittest discover -s tests

Author
------
Carlos Ulisses Flores, ORCID https://orcid.org/0000-0002-6034-7765
"""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def cff(key):
    """Return one top-level scalar of ``CITATION.cff``."""
    text = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    return re.search(rf'^{key}:\s*"?([^"\n]+)"?\s*$', text, re.M).group(1).strip()


class BrandNumbers(unittest.TestCase):
    """The sheet of numbers behind the pictures."""

    def setUp(self):
        """Load the sheet."""
        self.sheet = json.loads((ROOT / "assets/brand/numbers.json").read_text(encoding="utf-8"))

    def test_languages_match_the_readme_files(self):
        """One README per language besides the hub."""
        self.assertEqual(self.sheet["languages"], len(list(ROOT.glob("README-*.md"))))

    def test_citation_fields_match(self):
        """Edition, licence and version DOI come from ``CITATION.cff``."""
        for key, field in (("edition", "version"), ("license", "license"), ("doi", "doi")):
            self.assertEqual(self.sheet[key], cff(field))

    def test_every_readme_has_its_pictures(self):
        """Banner, cards and recording are embedded in the hub and in each language."""
        for readme in ["README.md", *sorted(p.name for p in ROOT.glob("README-*.md"))]:
            text = (ROOT / readme).read_text(encoding="utf-8")
            for part in ("assets/brand/banner", "assets/brand/cards", "assets/demo/cite-"):
                self.assertIn(part, text, f"{readme} lacks {part}")

    def test_every_picture_file_exists(self):
        """Each picture a README points to is in the repository."""
        for readme in ROOT.glob("README*.md"):
            for path in re.findall(
                r'(?:srcset|src)="(assets/[^"]+)"', readme.read_text(encoding="utf-8")
            ):
                self.assertTrue((ROOT / path).is_file(), f"{readme.name}: missing {path}")


if __name__ == "__main__":
    unittest.main()
