# Witness catalogue counts

`data/witnesses.csv` is a hand-coded, frozen table of the witnesses discussed in the paper: who reports the question or the self-name, in what language, at what remove from the speaker, with the date range of the surviving text and the year of first printing where the sources inspected establish it. `run_all.py` counts witnesses by type and remove and computes the years between composition and first printing; it writes `output/results.json`.

Run: `uv run python run_all.py`. Tests: `uv run python -m unittest test_catalogue`.

The paper's numbers come from the recorded run (`./papers run stii-romaneste --id catalogue --cwd simulation --artifact simulation/output/results.json --input simulation/data/witnesses.csv -- uv run python run_all.py`).
