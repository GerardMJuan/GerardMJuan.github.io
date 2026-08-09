#!/usr/bin/env python3
"""Focused regression tests for the publication BibTeX importer."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import import_bibtex


class ImportBibtexTests(unittest.TestCase):
    def test_braced_group_authors_are_kept_as_literal_names(self) -> None:
        authors = import_bibtex.format_authors(
            "Martí-Juan, Gerard and Lorenzi, Marco and "
            "{Alzheimer's Disease Neuroimaging Initiative}"
        )

        self.assertEqual(
            authors,
            "Martí-Juan, G., Lorenzi, M., Alzheimer's Disease Neuroimaging Initiative",
        )

    def test_to_record_preserves_group_authors_from_bibtex(self) -> None:
        bibtex = """@article{example,
          author = {Martí-Juan, Gerard and {The ALFA Study}},
          title = {A {Protected} title},
          journal = {Example Journal},
          year = {2026}
        }"""

        record = import_bibtex.to_record(import_bibtex.parse_bibtex(bibtex)[0])

        self.assertIsNotNone(record)
        assert record is not None
        self.assertEqual(record["authors"], "Martí-Juan, G., The ALFA Study")
        self.assertEqual(record["title"], "A Protected title")


if __name__ == "__main__":
    unittest.main()
