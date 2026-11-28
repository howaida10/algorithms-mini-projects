"""Empirical analysis of insertion sort (comparisons, shifts, running time) vs merge sort.

Usage: python experiment.py [--quick]
Writes results/insertion_results.csv and (if matplotlib exists) results/*.png
"""
import csv, os, random, sys, time
from insertion import insertion_sort_counted, merge_sort
from _common_plot import have_matplotlib

SIZES = [100, 250, 500, 1000, 2000, 3000, 4000, 5000]
KINDS = ["sorted", "reversed", "random"]
REPEATS = 3


def make(kind, n, seed=7):
    if kind == "sorted":
        return list(range(n))
    if kind == "reversed":
        return list(range(n, 0, -1))
    r = random.Random(seed)
    return [r.randint(0, 10 * n) for _ in range(n)]


def best(fn, data):
    b = float("inf")
    for _ in range(REPEATS):
        t = time.perf_counter(); out = fn(data); b = min(b, time.perf_counter() - t)
    return b, out


def main():
    sizes = [100, 200] if "--quick" in sys.argv else SIZES
    os.makedirs("results", exist_ok=True)
    rows = []
    for kind in KINDS:
        for n in sizes:
            data = make(kind, n)
            t_ins, (out, comps, shifts) = best(insertion_sort_counted, data)
            assert out == sorted(data)
            t_mrg, out2 = best(merge_sort, data)
            assert out2 == sorted(data)
            rows.append([kind, n, comps, shifts, f"{t_ins:.6f}", f"{t_mrg:.6f}"])
            print(f"{kind:9s} n={n:<5d} comps={comps:<9d} shifts={shifts:<9d} "
                  f"insertion={t_ins*1000:9.2f} ms  merge={t_mrg*1000:7.2f} ms")
    with open("results/insertion_results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["input", "n", "comparisons", "shifts", "insertion_seconds", "merge_seconds"])
        w.writerows(rows)

    if have_matplotlib():
        import matplotlib.pyplot as plt
        # Figure 1: insertion sort running time vs n, with O(n) and O(n^2) reference curves
        fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
        for ax, kind in zip(axes, KINDS):
            pts = [(r[1], float(r[4])) for r in rows if r[0] == kind]
            ns, ts = zip(*pts)
            ax.plot(ns, ts, "o-", label="measured insertion sort")
            # scale reference curves to pass through the largest measured point
            ax.plot(ns, [ts[-1] * n / ns[-1] for n in ns], "--", label="c*n  (O(n))")
            ax.plot(ns, [ts[-1] * (n / ns[-1]) ** 2 for n in ns], ":", label="c*n^2  (O(n^2))")
            ax.set_title(f"{kind} input"); ax.set_xlabel("n"); ax.set_ylabel("seconds")
            ax.grid(alpha=0.3); ax.legend()
        fig.tight_layout(); fig.savefig("results/insertion_vs_curves.png", dpi=130)
        # Figure 2: insertion vs merge on random input
        fig, ax = plt.subplots(figsize=(6.5, 4.5))
        for col, label in [(4, "insertion"), (5, "merge")]:
            pts = [(r[1], float(r[col])) for r in rows if r[0] == "random"]
            ax.plot(*zip(*pts), "o-", label=label)
        ax.set_title("random input: insertion vs merge sort"); ax.set_xlabel("n"); ax.set_ylabel("seconds")
        ax.grid(alpha=0.3); ax.legend(); fig.tight_layout()
        fig.savefig("results/insertion_vs_merge.png", dpi=130)
        # Figure 3: shifts
        fig, ax = plt.subplots(figsize=(6.5, 4.5))
        for kind in KINDS:
            pts = [(r[1], r[3]) for r in rows if r[0] == kind]
            ax.plot(*zip(*pts), "o-", label=kind)
        ax.set_yscale("symlog"); ax.set_title("shifts vs n"); ax.set_xlabel("n"); ax.set_ylabel("shifts")
        ax.grid(alpha=0.3); ax.legend(); fig.tight_layout()
        fig.savefig("results/shifts.png", dpi=130)
        print("saved plots in results/")


if __name__ == "__main__":
    main()
