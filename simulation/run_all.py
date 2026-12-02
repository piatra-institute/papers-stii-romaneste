"""Recorded run: summarise the frozen witness catalogue and write output/results.json."""
from __future__ import annotations

import hashlib
import json
import platform
import sys
from pathlib import Path

from catalogue import load, summarise

HERE = Path(__file__).resolve().parent
DATA = HERE / "data" / "witnesses.csv"
OUT = HERE / "output" / "results.json"


def main() -> int:
    rows = load(DATA)
    results = summarise(rows)
    results["provenance"] = {
        "data_sha256": hashlib.sha256(DATA.read_bytes()).hexdigest(),
        "python": platform.python_version(),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(results, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
