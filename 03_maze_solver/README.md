# 03 Maze Solver (BFS and DFS)

Generates random mazes (and reads your own) and solves them with BFS (shortest path) and DFS (any path).

```bash
python solve.py                                  # 10x10 maze, prints BFS and DFS paths as text
python solve.py --rows 15 --cols 25 --seed 3 --loops 0.1
python solve.py --file my_maze.txt               # '#' wall, ' ' open, 'S' start, 'E' end
python experiment.py                             # 20 mazes x 4 sizes x 3 loop settings; CSV + PNG in results/
python -m unittest -q
```

`--loops` is the fraction of extra walls removed. 0 = a perfect maze (exactly one path); larger values give
several routes, which is where BFS and DFS differ.
Files: `maze.py`, `solve.py`, `experiment.py`, `test_maze.py`, `REPORT.md`, `REFLECTION.md`.
