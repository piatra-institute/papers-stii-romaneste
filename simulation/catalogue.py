"""Counts over the frozen table of witnesses to the language question (data/witnesses.csv).

Dates of writing are intervals [text_date_min, text_date_max]; an empty bound is open. Gaps between
writing and first printing are therefore reported as bounds: gap_min = first_print - text_date_max
(None when the upper bound is open) and gap_max = first_print - text_date_min. Standard library only.
"""
from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path


def load(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def as_int(value: str) -> int | None:
    value = (value or "").strip()
    return int(value) if value else None


def gap_bounds(row: dict) -> dict:
    lo, hi, fp = as_int(row["text_date_min"]), as_int(row["text_date_max"]), as_int(row["first_print"])
    return {"min": None if hi is None else fp - hi, "max": fp - lo}


def summarise(rows: list[dict]) -> dict:
    gaps = {r["id"]: gap_bounds(r) for r in rows}
    certain_century = [k for k, g in gaps.items() if g["min"] is not None and g["min"] >= 100]
    possible_century = [k for k, g in gaps.items() if k not in certain_century and g["max"] >= 100]
    within_decade = [k for k, g in gaps.items() if g["max"] <= 10]
    wolf = next(r for r in rows if r["id"] == "wolf")
    dv = next(r for r in rows if r["id"] == "dellavalle")
    return {
        "n_witnesses": len(rows),
        "in_romanian_words": sum(r["question_in_romanian_words"] == "1" for r in rows),
        "latin_only": sum(r["question_in_romanian_words"] == "0" for r in rows),
        "insiders": sum(r["insider"] == "1" for r in rows),
        "outsiders": sum(r["insider"] == "0" for r in rows),
        "by_remove": dict(sorted(Counter(r["remove"] for r in rows).items())),
        "by_report_language": dict(sorted(Counter(r["report_language"] for r in rows).items())),
        "dates": {r["id"]: {"text_date_min": as_int(r["text_date_min"]), "text_date_max": as_int(r["text_date_max"]),
                            "first_print": as_int(r["first_print"]), "event_date": as_int(r["event_date"])} for r in rows},
        "print_gap_years": gaps,
        "n_gap_at_least_century_certain": len(certain_century),
        "n_gap_at_least_century_possible_only": len(possible_century),
        "n_gap_at_most_decade": len(within_decade),
        "earliest_first_print": min(as_int(r["first_print"]) for r in rows),
        "first_prints_sorted": sorted(as_int(r["first_print"]) for r in rows),
        "wolf_event_to_print_years": as_int(wolf["first_print"]) - as_int(wolf["event_date"]),
        "dellavalle_journey_to_recension_min_years": as_int(dv["text_date_min"]) - as_int(dv["event_date"]),
    }
