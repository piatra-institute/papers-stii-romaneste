"""Tests for the catalogue counts (run with: uv run python -m unittest test_catalogue)."""
import unittest
from pathlib import Path

from catalogue import load, summarise

ROWS = load(Path(__file__).resolve().parent / "data" / "witnesses.csv")


class CatalogueTest(unittest.TestCase):
    def test_partitions_add_up(self):
        r = summarise(ROWS)
        q = r["question"]
        self.assertEqual(q["in_romanian_words"] + q["latin_only"], q["n"])
        self.assertEqual(q["insiders"] + q["outsiders"], q["n"])
        self.assertEqual(sum(r["by_remove"].values()), r["n_early_witnesses"])
        g = r["question_print_gap"]
        self.assertEqual(g["n_dated"] + g["n_undated"], q["n"])

    def test_known_rows(self):
        r = summarise(ROWS)
        self.assertEqual(r["print_gap_years"]["elementa"], 0)
        self.assertEqual(r["print_gap_years"]["nicholas"], 1915 - 1473)

    def test_ids_unique(self):
        ids = [row["id"] for row in ROWS]
        self.assertEqual(len(ids), len(set(ids)))


if __name__ == "__main__":
    unittest.main()
