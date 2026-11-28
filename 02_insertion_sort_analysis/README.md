# 02 Empirical Analysis of Insertion Sort

Insertion sort that counts comparisons and shifts, timed for n = 100 to 5,000 on sorted, reverse-sorted and
random input, compared with O(n) and O(n^2) curves and with merge sort.

```bash
python experiment.py          # about 20 s; writes results/insertion_results.csv and 3 PNG plots
python experiment.py --quick
python -m unittest -q         # includes the lecture answer-key examples ([4,3,2,1] -> 6 comparisons, 6 shifts)
```

Files: `insertion.py`, `experiment.py`, `test_insertion.py`, `REPORT.md`, `REFLECTION.md`.
