# Algorithms Mini Projects

Four mini projects for the Algorithms course, one per lecture topic. Pure Python 3 (standard library only).
`matplotlib` is optional: it is only used to draw plots. All results are always written to CSV, so every
program runs without it.

| Folder | Lecture topic | Project |
|---|---|---|
| `01_sorting_benchmark_lab` | Divide and Conquer | Sorting Benchmark Lab |
| `02_insertion_sort_analysis` | Algorithm Analysis | Empirical analysis of insertion sort |
| `03_maze_solver` | Graphs (BFS / DFS) | Maze Solver |
| `04_top_k_frequent_words` | Heaps | Top-K Frequent Words |

Each folder has: code, `README.md` (how to run), `REPORT.md` (method, complexity, measured experiments,
conclusion), `REFLECTION.md`, unit tests (`test_*.py`) and a `results/` folder (CSV + PNG plots).

## Author

- Name: **Howaida Mahmoud al essaway: write your name here**
- Student ID: **231049: write your student ID here**

## Run everything

```bash
cd 01_sorting_benchmark_lab && python benchmark.py && python -m unittest -q && cd ..
cd 02_insertion_sort_analysis && python experiment.py && python -m unittest -q && cd ..
cd 03_maze_solver && python solve.py && python experiment.py && python -m unittest -q && cd ..
cd 04_top_k_frequent_words && python run.py && python experiment.py && python -m unittest -q && cd ..
```

Add `--quick` to any `benchmark.py` / `experiment.py` for a fast smoke run (small sizes).
The numbers in the reports come from the CSV files in each `results/` folder, measured on one machine
(Python 3.10, single core). Timings will differ on your computer; the shapes and the operation counts will not.
