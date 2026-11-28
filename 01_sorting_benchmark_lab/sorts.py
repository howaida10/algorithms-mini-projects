"""Four sorts compared in the benchmark: insertion, merge, quick, and Python's built-in sorted()."""
import random


def insertion_sort(a):
    a = list(a)
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def merge_sort(a):
    a = list(a)
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


def quick_sort(a, seed=0):
    """Randomised quicksort with 3-way partition (safe on sorted, reversed and duplicate-heavy data)."""
    rng = random.Random(seed)
    a = list(a)

    def go(lo, hi):
        while lo < hi:
            p = a[rng.randint(lo, hi)]
            lt, i, gt = lo, lo, hi
            while i <= gt:
                if a[i] < p:
                    a[lt], a[i] = a[i], a[lt]; lt += 1; i += 1
                elif a[i] > p:
                    a[i], a[gt] = a[gt], a[i]; gt -= 1
                else:
                    i += 1
            # recurse on the smaller side, loop on the larger: depth O(log n)
            if lt - lo < hi - gt:
                go(lo, lt - 1); lo = gt + 1
            else:
                go(gt + 1, hi); hi = lt - 1

    go(0, len(a) - 1)
    return a


def python_sorted(a):
    return sorted(a)


ALGORITHMS = {
    "insertion": insertion_sort,
    "merge": merge_sort,
    "quick": quick_sort,
    "python_sorted": python_sorted,
}
