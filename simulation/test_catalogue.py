"""Tests for the catalogue counts (run with: uv run python -m unittest test_catalogue)."""
import unittest
from pathlib import Path

from catalogue import gap_bounds, load, summarise

ROWS = load(Path(__file__).resolve().parent / "data" / "witnesses.csv")


class CatalogueTest(unittest.TestCase):
    def test_partitions_add_up(self):
        r = summarise(ROWS)
        self.assertEqual(r["in_romanian_words"] + r["latin_only"], r["n_witnesses"])
        self.assertEqual(r["insiders"] + r["outsiders"], r["n_witnesses"])
        self.assertEqual(sum(r["by_remove"].values()), r["n_witnesses"])

    def test_open_bound(self):
        dv = next(row for row in ROWS if row["id"] == "dellavalle")
        self.assertIsNone(gap_bounds(dv)["min"])
        self.assertEqual(gap_bounds(dv)["max"], 1857 - 1570)

    def test_interval_bounds(self):
        nich = next(row for row in ROWS if row["id"] == "nicholas")
        self.assertEqual(gap_bounds(nich), {"min": 1915 - 1473, "max": 1915 - 1472})

    def test_ids_unique(self):
        ids = [row["id"] for row in ROWS]
        self.assertEqual(len(ids), len(set(ids)))


if __name__ == "__main__":
    unittest.main()
