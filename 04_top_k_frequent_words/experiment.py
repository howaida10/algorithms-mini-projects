"""Time min-heap top-k vs full sort vs Counter.most_common on synthetic Zipf-distributed text.

Usage: python experiment.py [--quick]
Writes results/topk_results.csv and (if matplotlib exists) results/topk_*.png
"""
import csv, os, random, sys, time
from topk import count_words, top_k_heap, top_k_sort, top_k_most_common
from _common_plot import have_matplotlib

REPEATS = 5


def zipf_words(n_tokens, vocab, seed=11):
    """Words w0..w{vocab-1}; word i has probability proportional to 1/(i+1) (Zipf's law, like real text)."""
    rng = random.Random(seed)
    names = [f"w{i}" for i in range(vocab)]
    weights = [1.0 / (i + 1) for i in range(vocab)]
    return rng.choices(names, weights=weights, k=n_tokens)


def best(fn, *args):
    b = float("inf")
    for _ in range(REPEATS):
        t = time.perf_counter(); out = fn(*args); b = min(b, time.perf_counter() - t)
    return b, out


def main():
    quick = "--quick" in sys.argv
    os.makedirs("results", exist_ok=True)
    rows = []
    # Experiment A: grow the number of distinct words m (k = 10)
    # Experiment B: grow k with m fixed
    plan = [("vocab", 200_000, v, 10) for v in ([1000, 5000] if quick else [1000, 5000, 20000, 50000, 100000])]
    plan += [("k", 200_000, 50000, k) for k in ([1, 10] if quick else [1, 10, 100, 1000, 10000])]
    for exp, tokens, vocab, k in plan:
        counts = count_words(zipf_words(tokens, vocab))
        m = len(counts)
        th, rh = best(top_k_heap, counts, k)
        ts, rs = best(top_k_sort, counts, k)
        tm, rm = best(top_k_most_common, counts, k)
        assert rh == rs, "heap and sort results must be identical"
        assert [c for _, c in rh] == [c for _, c in rm], "counts must match most_common"
        rows.append([exp, tokens, vocab, m, k, f"{th:.6f}", f"{ts:.6f}", f"{tm:.6f}"])
        print(f"{exp:5s} distinct={m:<7d} k={k:<6d} heap={th*1000:8.2f} ms  sort={ts*1000:8.2f} ms  most_common={tm*1000:8.2f} ms")
    with open("results/topk_results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["experiment", "tokens", "vocab_size", "distinct_words", "k", "heap_s", "sort_s", "most_common_s"])
        w.writerows(rows)
    if have_matplotlib():
        import matplotlib.pyplot as plt
        for exp, xcol, xlabel, fname in (("vocab", 3, "distinct words m (k=10)", "topk_vs_distinct.png"),
                                         ("k", 4, "k (m fixed)", "topk_vs_k.png")):
            sel = [r for r in rows if r[0] == exp]
            fig, ax = plt.subplots(figsize=(6.5, 4.5))
            for col, label in ((5, "min-heap size k"), (6, "full sort"), (7, "Counter.most_common")):
                ax.plot([r[xcol] for r in sel], [float(r[col]) for r in sel], "o-", label=label)
            ax.set_xscale("log"); ax.set_xlabel(xlabel); ax.set_ylabel("seconds")
            ax.grid(alpha=0.3, which="both"); ax.legend(); fig.tight_layout()
            fig.savefig("results/" + fname, dpi=130)
        print("saved plots in results/")


if __name__ == "__main__":
    main()
