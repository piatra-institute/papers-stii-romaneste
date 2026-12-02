# Witness catalogue counts

`data/witnesses.csv` is a hand-coded, frozen table of the seven texts in the paper that record the question about knowing the language: who reports it, in what language, at what remove from the speaker, the date of the surviving text as an interval (an empty bound is open), and the year of first printing. `run_all.py` counts the witnesses by type and remove and reports the years between writing and first printing as bounds; it writes `output/results.json`.

Run: `uv run python run_all.py`. Tests: `uv run python -m unittest test_catalogue`.

The paper's numbers come from the recorded run (`./papers run stii-romaneste --id catalogue --cwd simulation --artifact simulation/output/results.json --input simulation/data/witnesses.csv -- uv run python run_all.py`).
