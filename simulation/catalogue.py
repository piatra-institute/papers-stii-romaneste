"""Counts over the frozen witness table (data/witnesses.csv). Standard library only."""
from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

ENDPOINT = "maiorescu"


def load(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def as_int(value: str) -> int | None:
    value = (value or "").strip()
    return int(value) if value else None


def summarise(rows: list[dict]) -> dict:
    early = [r for r in rows if r["id"] != ENDPOINT]
    question = [r for r in early if r["has_question"] == "1"]
    gaps = {}
    for r in early:
        to, fp = as_int(r["text_date_to"]), as_int(r["first_print"])
        if r["first_print_verified"] == "1" and to is not None and fp is not None:
            gaps[r["id"]] = fp - to
    q_gaps = {k: v for k, v in gaps.items() if any(r["id"] == k for r in question)}
    q_prints = [as_int(r["first_print"]) for r in question if r["id"] in q_gaps]
    wolf = next(r for r in early if r["id"] == "wolf")
    dv = next(r for r in early if r["id"] == "dellavalle")
    return {
        "n_rows": len(rows),
        "n_early_witnesses": len(early),
        "question": {
            "n": len(question),
            "in_romanian_words": sum(r["question_in_romanian_words"] == "1" for r in question),
            "latin_only": sum(r["question_in_romanian_words"] == "0" for r in question),
            "insiders": sum(r["insider"] == "1" for r in question),
            "outsiders": sum(r["insider"] == "0" for r in question),
            "by_remove": dict(sorted(Counter(r["remove"] for r in question).items())),
        },
        "self_name": {"n": sum(r["has_self_name"] == "1" for r in early)},
        "by_remove": dict(sorted(Counter(r["remove"] for r in early).items())),
        "by_report_language": dict(sorted(Counter(r["report_language"] for r in early).items())),
        "print_gap_years": dict(sorted(gaps.items())),
        "question_print_gap": {
            "n_dated": len(q_gaps),
            "n_undated": len(question) - len(q_gaps),
            "n_at_least_century": sum(v >= 100 for v in q_gaps.values()),
            "n_printed_at_composition": sum(v == 0 for v in q_gaps.values()),
            "max_years": max(q_gaps.values()),
            "earliest_print_year": min(q_prints),
        },
        "wolf_event_to_print_years": as_int(wolf["first_print"]) - as_int(wolf["event_date"]),
        "dellavalle_journey_to_surviving_recension_min_years": as_int(dv["text_date_from"]) - as_int(dv["event_date"]),
    }
