# 01 Sorting Benchmark Lab

Compares insertion sort, merge sort, randomised quicksort and Python's built-in `sorted()` on sorted,
reverse-sorted and random data.

```bash
python benchmark.py          # full run, about 1 minute; writes results/benchmark.csv and results/benchmark.png
python benchmark.py --quick  # tiny run
python -m unittest -q        # tests
```

Files: `sorts.py` (algorithms), `benchmark.py` (experiment), `test_sorts.py`, `REPORT.md`, `REFLECTION.md`.
Insertion sort is skipped at n = 100,000 because it would take many minutes in pure Python.
