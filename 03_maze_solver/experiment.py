"""Compare BFS and DFS on random mazes. Writes results/maze_results.csv, results/maze_example.png.

Usage: python experiment.py [--quick]
"""
import csv, os, sys, time
from maze import generate, bfs, dfs
from _common_plot import have_matplotlib

SIZES = [10, 20, 40, 80]       # maze is SIZE x SIZE cells
LOOPS = [0.0, 0.05, 0.2]
SEEDS = range(20)              # 20 random mazes per setting


def main():
    sizes = [10] if "--quick" in sys.argv else SIZES
    seeds = range(3) if "--quick" in sys.argv else SEEDS
    os.makedirs("results", exist_ok=True)
    rows = []
    for n in sizes:
        for loops in LOOPS:
            acc = dict(bl=0, dl=0, bv=0, dv=0, bt=0.0, dt=0.0, dlonger=0)
            for s in seeds:
                m = generate(n, n, s, loops)
                t = time.perf_counter(); bp, bv = bfs(m); acc["bt"] += time.perf_counter() - t
                t = time.perf_counter(); dp, dv = dfs(m); acc["dt"] += time.perf_counter() - t
                assert bp and dp, "generated maze must be solvable"
                assert len(dp) >= len(bp), "BFS must give the shortest path"
                acc["bl"] += len(bp) - 1; acc["dl"] += len(dp) - 1
                acc["bv"] += bv; acc["dv"] += dv
                acc["dlonger"] += len(dp) > len(bp)
            k = len(seeds)
            rows.append([n, loops, k, acc["bl"] / k, acc["dl"] / k, acc["bv"] / k, acc["dv"] / k,
                         acc["dlonger"], f'{acc["bt"]/k:.6f}', f'{acc["dt"]/k:.6f}'])
            print(f"{n}x{n} loops={loops:<5} bfs_len={rows[-1][3]:8.1f} dfs_len={rows[-1][4]:8.1f} "
                  f"bfs_visited={rows[-1][5]:8.1f} dfs_visited={rows[-1][6]:8.1f} dfs_longer_in={acc['dlonger']}/{k}")
    with open("results/maze_results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["size", "loops", "mazes", "avg_bfs_len", "avg_dfs_len", "avg_bfs_visited",
                    "avg_dfs_visited", "mazes_where_dfs_longer", "avg_bfs_seconds", "avg_dfs_seconds"])
        w.writerows(rows)
    if have_matplotlib():
        import matplotlib.pyplot as plt
        m = generate(20, 20, 4, 0.05)
        bp, _ = bfs(m); dp, _ = dfs(m)
        fig, axes = plt.subplots(1, 2, figsize=(11, 5.5))
        for ax, p, title in ((axes[0], bp, f"BFS shortest path ({len(bp)-1} steps)"),
                             (axes[1], dp, f"DFS path ({len(dp)-1} steps)")):
            ax.imshow([[1 if ch == "#" else 0 for ch in row] for row in m], cmap="Greys")
            ax.plot([c for _, c in p], [r for r, _ in p], color="red", linewidth=2)
            ax.set_title(title); ax.axis("off")
        fig.tight_layout(); fig.savefig("results/maze_example.png", dpi=130)
        fig, ax = plt.subplots(figsize=(6.5, 4.5))
        for loops in LOOPS:
            sel = [r for r in rows if r[1] == loops]
            if sel:
                ax.plot([r[0] for r in sel], [r[3] for r in sel], "o-", label=f"BFS len, loops={loops}")
                ax.plot([r[0] for r in sel], [r[4] for r in sel], "s--", label=f"DFS len, loops={loops}")
        ax.set_xlabel("maze size (cells per side)"); ax.set_ylabel("avg path length (steps)")
        ax.grid(alpha=0.3); ax.legend(fontsize=7); fig.tight_layout()
        fig.savefig("results/maze_path_lengths.png", dpi=130)
        print("saved plots in results/")


if __name__ == "__main__":
    main()
