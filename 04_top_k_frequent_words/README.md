# 04 Top-K Frequent Words (min-heap)

Finds the k most frequent words in a text using a min-heap of size k (`heapq`).

```bash
python run.py                          # sample_text.txt, k = 10
python run.py --file mybook.txt -k 20
python experiment.py                   # timing vs full sort and Counter.most_common; CSV + PNG in results/
python -m unittest -q
```

Files: `topk.py`, `run.py`, `experiment.py`, `sample_text.txt`, `test_topk.py`, `REPORT.md`, `REFLECTION.md`.
Ties are broken alphabetically so output is deterministic.
