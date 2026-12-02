# Știi românește?: Early Witnesses to a Language Question

A dated and located catalogue of the seven early texts that record the Romanian question *Știi românește?* ("Do you know Romanian?"), from Nicholas of Modruš in 1472-73 to Andreas Wolf's book of 1805, read against Junimea's 1866 orthography pamphlet. Each witness is quoted from an inspected scan or edition, with its remove from the speakers and the interval between writing and first printing; a recorded run counts the set from a frozen table and reports the gaps as bounds.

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
