# Știi românește?: Early Witnesses to a Question and a Name

A dated and located catalogue of the early witnesses to the Romanian question *Știi românește?* ("Do you know Romanian?") and to the self-name *rumân/român*, from Nicholas of Modruš about 1473 to Andreas Wolf's book of 1805, with Junimea's 1866 orthography pamphlet as endpoint. Each witness is quoted from an inspected scan or edition, with its remove from the speakers and the dates of writing and first printing; a recorded run counts the witnesses from a frozen table.

[Read the paper](https://piatra.institute/papers/stii-romaneste.pdf)

## Build

```bash
uv run build.py          # -> paper/PAPER.pdf  (vendored canonical recipe)
```

Requires `pandoc` and `xelatex` on PATH. From the workspace you can also run `papers build stii-romaneste`.

## Counts

```bash
cd simulation && uv run python run_all.py
```

The witness table is `simulation/data/witnesses.csv`. `scripts/build_claims.py` regenerates `claims.yaml`; `scripts/audit_numerals.py` checks that every numeral in the paper is bound.
