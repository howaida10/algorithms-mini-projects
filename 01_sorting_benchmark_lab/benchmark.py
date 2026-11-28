"""Benchmark insertion, merge, quick and sorted() on sorted / reversed / random data.

Usage:  python benchmark.py [--quick]
Writes results/benchmark.csv and (if matplotlib exists) results/benchmark.png
"""
import csv, os, random, sys, time
from sorts import ALGORITHMS
from _common_plot import have_matplotlib

SIZES = [10**3, 10**4, 10**5]
INSERTION_MAX_N = 10**4      # insertion sort is O(n^2): 10^5 would take many minutes in pure Python
KINDS = ["sorted", "reversed", "random"]
REPEATS = 3                   # report the best (minimum) of 3 runs to reduce noise


def make_data(kind, n, seed=42):
    if kind == "sorted":
        return list(range(n))
    if kind == "reversed":
        return list(range(n, 0, -1))
    rng = random.Random(seed)
    return [rng.randint(0, n) for _ in range(n)]


def best_time(fn, data):
    best = float("inf")
    for _ in range(REPEATS):
        t = time.perf_counter()
        out = fn(data)
        best = min(best, time.perf_counter() - t)
    assert out == sorted(data), f"{fn.__name__} produced a wrong result"
    return best


def main():
    sizes = [10**2, 10**3] if "--quick" in sys.argv else SIZES
    os.makedirs("results", exist_ok=True)
    rows = []
    for kind in KINDS:
        for n in sizes:
            data = make_data(kind, n)
            for name, fn in ALGORITHMS.items():
                if name == "insertion" and n > INSERTION_MAX_N:
                    continue
                t = best_time(fn, data)
                rows.append((kind, n, name, t))
                print(f"{kind:9s} n={n:<7d} {name:14s} {t*1000:12.3f} ms")
    with open("results/benchmark.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["input", "n", "algorithm", "seconds"])
        for r in rows:
            w.writerow([r[0], r[1], r[2], f"{r[3]:.6f}"])
    if have_matplotlib():
        import matplotlib.pyplot as plt
        fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
        for ax, kind in zip(axes, KINDS):
            for name in ALGORITHMS:
                pts = [(r[1], r[3]) for r in rows if r[0] == kind and r[2] == name]
                if pts:
                    ax.plot(*zip(*pts), marker="o", label=name)
            ax.set_xscale("log"); ax.set_yscale("log")
            ax.set_title(f"{kind} input"); ax.set_xlabel("n"); ax.set_ylabel("seconds")
            ax.grid(True, which="both", alpha=0.3); ax.legend()
        fig.tight_layout()
        fig.savefig("results/benchmark.png", dpi=130)
        print("saved results/benchmark.png")


if __name__ == "__main__":
    main()
