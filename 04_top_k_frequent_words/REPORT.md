# Report: Top-K Frequent Words

## Problem
Given a long text, report the k most frequent words without sorting every distinct word.

## Method
1. Tokenise (lowercase letters and apostrophes) and count with `collections.Counter`: O(n) for n words.
2. Min-heap of size k (`heapq`): push (count, word) pairs; once the heap holds k items, replace the root only
   when the new pair is better. The root is always the weakest of the current top k. Ties: higher count first, then A to Z.
3. Compared with (a) sorting all m distinct words and slicing, (b) `Counter.most_common(k)` (library, C implementation).
Unit tests check the heap result equals the full sort for 50 random counters and k in {0, 1, 5, 40, 100}.

## Complexity
- Heap method: O(m log k) time for m distinct words, O(k) extra space (plus the counter).
- Full sort: O(m log m) time.
- Counting: O(n), the same for both.

## Experiments (from `results/topk_results.csv`)
Synthetic text of 200,000 tokens drawn with Zipf-like frequencies (word i has probability proportional to 1/(i+1)),
so the vocabulary behaves like natural language. No real corpus was used. Best of 5 runs, times in ms, counting not included.

Vary the number of distinct words (k = 10):
| distinct words m | heap | full sort | most_common |
|---|---|---|---|
| 1,000 | 0.15 | 0.23 | 0.04 |
| 4,987 | 0.74 | 1.84 | 0.18 |
| 16,802 | 2.52 | 8.49 | 0.62 |
| 28,719 | 4.42 | 16.81 | 1.29 |
| 38,049 | 5.80 | 24.61 | 1.60 |

Vary k (m = 28,719):
| k | heap | full sort | most_common |
|---|---|---|---|
| 1 | 4.42 | 17.29 | 0.94 |
| 10 | 4.35 | 17.31 | 1.28 |
| 100 | 4.46 | 17.39 | 1.29 |
| 1,000 | 6.46 | 17.38 | 1.87 |
| 10,000 | 31.04 | 18.00 | 7.20 |

Plots: `results/topk_vs_distinct.png`, `results/topk_vs_k.png`.

## Analysis
- Time of the heap method grows about linearly with m (5.80 ms at m = 38,049 vs 0.74 ms at 4,987, 7.8x more time for 7.6x more words)
  and stays flat for k from 1 to 100 (4.42, 4.35, 4.46 ms), as O(m log k) predicts since log k is tiny.
- For small k the heap was about 4x faster than a full sort at 28,719 words (4.4 vs 16.8 ms), and the gap grew with m
  (4.2x at 38,049 words).
- When k becomes large the advantage disappears: at k = 10,000 the heap (31 ms) was slower than the full sort (18 ms).
  The heap does log k work per replacement and Python-level heap operations are costly; the sort runs in C.
- `Counter.most_common` was the fastest overall (about 3x faster than my heap at k = 10) because its core is implemented
  in C. My heap version is the one that shows the algorithm; the library is what to use in practice.

## Conclusion
A size-k min-heap gives O(m log k) time and O(k) memory, which beats sorting all distinct words when k is much smaller than m.
For k close to m, sort instead.

## Limitations
Synthetic Zipf data, not real text (`sample_text.txt` is a small hand-written paragraph used only for the demo).
Single machine, best-of-5, Python overhead dominates constants, and word counting time was not part of the comparison.
