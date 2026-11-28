"""Command-line maze solver.

  python solve.py                       # generate a 10x10 maze (seed 1), solve with BFS and DFS
  python solve.py --rows 15 --cols 25 --seed 3 --loops 0.1
  python solve.py --file my_maze.txt    # '#' wall, ' ' open, 'S' start, 'E' end
"""
import argparse
from maze import generate, bfs, dfs, render


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", type=int, default=10)
    ap.add_argument("--cols", type=int, default=10)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--loops", type=float, default=0.1)
    ap.add_argument("--file")
    a = ap.parse_args()
    if a.file:
        with open(a.file) as f:
            m = f.read().splitlines()
    else:
        m = generate(a.rows, a.cols, a.seed, a.loops)
    print("MAZE\n" + render(m))
    for name, fn in (("BFS (shortest path)", bfs), ("DFS (any path)", dfs)):
        p, v = fn(m)
        print(f"\n{name}: ", end="")
        if p is None:
            print("no path")
        else:
            print(f"path length {len(p) - 1} steps, {v} cells visited")
            print(render(m, p))


if __name__ == "__main__":
    main()
