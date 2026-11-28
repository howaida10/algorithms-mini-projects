"""Maze generation and solving with BFS (shortest path) and DFS (any path).

A maze is a list of strings: '#' wall, ' ' open, 'S' start, 'E' end.
"""
import random
from collections import deque

DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # up, right, down, left


def generate(rows, cols, seed=0, loops=0.0):
    """Random maze on a (2*rows+1) x (2*cols+1) grid using an iterative DFS 'recursive backtracker'.

    loops: fraction of extra interior walls to knock down. 0.0 gives a perfect maze (exactly one
    path between any two cells), so BFS and DFS agree; loops > 0 creates alternative routes.
    """
    rng = random.Random(seed)
    h, w = 2 * rows + 1, 2 * cols + 1
    g = [["#"] * w for _ in range(h)]
    g[1][1] = " "
    stack, seen = [(1, 1)], {(1, 1)}
    while stack:
        r, c = stack[-1]
        nbrs = [(r + 2 * dr, c + 2 * dc, dr, dc) for dr, dc in DIRS
                if 0 < r + 2 * dr < h and 0 < c + 2 * dc < w and (r + 2 * dr, c + 2 * dc) not in seen]
        if not nbrs:
            stack.pop()
            continue
        nr, nc, dr, dc = rng.choice(nbrs)
        g[r + dr][c + dc] = " "
        g[nr][nc] = " "
        seen.add((nr, nc))
        stack.append((nr, nc))
    if loops > 0:
        walls = [(r, c) for r in range(1, h - 1) for c in range(1, w - 1)
                 if g[r][c] == "#" and ((r % 2 == 1) != (c % 2 == 1))]
        rng.shuffle(walls)
        for r, c in walls[: int(len(walls) * loops)]:
            g[r][c] = " "
    g[1][1] = "S"
    g[h - 2][w - 2] = "E"
    return ["".join(row) for row in g]


def find(maze, ch):
    for r, row in enumerate(maze):
        c = row.find(ch)
        if c != -1:
            return r, c
    raise ValueError(f"maze has no {ch!r}")


def _neighbors(maze, r, c):
    for dr, dc in DIRS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(maze) and 0 <= nc < len(maze[nr]) and maze[nr][nc] != "#":
            yield nr, nc


def _path(parent, end):
    path = []
    while end is not None:
        path.append(end)
        end = parent[end]
    return path[::-1]


def bfs(maze):
    """Returns (path or None, number of cells visited). BFS path is the shortest."""
    s, e = find(maze, "S"), find(maze, "E")
    parent, q = {s: None}, deque([s])
    while q:
        cur = q.popleft()
        if cur == e:
            return _path(parent, e), len(parent)
        for nb in _neighbors(maze, *cur):
            if nb not in parent:
                parent[nb] = cur
                q.append(nb)
    return None, len(parent)


def dfs(maze):
    """Iterative DFS. Returns (path or None, cells visited). The path is valid but not necessarily shortest."""
    s, e = find(maze, "S"), find(maze, "E")
    parent, stack = {s: None}, [s]
    visited = 0
    seen = set()
    while stack:
        cur = stack.pop()
        if cur in seen:
            continue
        seen.add(cur)
        visited += 1
        if cur == e:
            return _path(parent, e), visited
        for nb in _neighbors(maze, *cur):
            if nb not in seen:
                parent[nb] = cur   # last discoverer wins; parent is always a visited cell
                stack.append(nb)
    return None, visited


def render(maze, path=None):
    g = [list(r) for r in maze]
    for r, c in (path or [])[1:-1]:
        g[r][c] = "."
    return "\n".join("".join(r) for r in g)
