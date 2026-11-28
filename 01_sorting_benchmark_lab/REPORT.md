# Report: Sorting Benchmark Lab

## Problem
Which sorting method is fastest for sorted, reverse-sorted and random data, and does the measured
behaviour match the theory?

## Method
Four algorithms in `sorts.py`: insertion sort, top-down merge sort, randomised quicksort (3-way partition,
recurses on the smaller side so depth stays O(log n)), and `sorted()` (Timsort, written in C).
Inputs: n = 1,000 / 10,000 / 100,000 integers (random inputs use a fixed seed). Each timing is the best of 3 runs
with `time.perf_counter`. Every output is checked against `sorted()`. Insertion sort was only run up to
n = 10,000.

## Complexity (theory)
| Algorithm | Best | Average | Worst | Extra space |
|---|---|---|---|---|
| Insertion | O(n) sorted | O(n^2) | O(n^2) reversed | O(1) |
| Merge | O(n log n) | O(n log n) | O(n log n) | O(n) |
| Quick (random pivot) | O(n log n) | O(n log n) | O(n^2), very unlikely | O(log n) |
| Timsort (`sorted`) | O(n) on sorted/reversed runs | O(n log n) | O(n log n) | O(n) |

## Experiments (measured, milliseconds, from `results/benchmark.csv`)
| input | n | insertion | merge | quick | sorted() |
|---|---|---|---|---|---|
| sorted | 1,000 | 0.073 | 0.878 | 1.341 | 0.004 |
| sorted | 10,000 | 0.737 | 10.535 | 16.450 | 0.031 |
| sorted | 100,000 | not run | 125.751 | 200.069 | 0.486 |
| reversed | 1,000 | 28.737 | 0.908 | 1.423 | 0.004 |
| reversed | 10,000 | 3070.767 | 11.052 | 16.586 | 0.038 |
| reversed | 100,000 | not run | 130.699 | 210.035 | 0.642 |
| random | 1,000 | 14.735 | 1.258 | 1.259 | 0.053 |
| random | 10,000 | 1606.414 | 16.364 | 15.676 | 0.925 |
| random | 100,000 | not run | 213.831 | 214.834 | 12.409 |

![benchmark](results/benchmark.png)

## Analysis
- Insertion sort: going from n = 1,000 to 10,000 (10x) made it 107x slower on reversed input (28.7 ms to 3071 ms)
  and 109x slower on random input. That is the O(n^2) signature (expected 100x). On sorted input it grew 10x
  (0.073 to 0.737 ms), which is O(n), and it was the fastest of our three hand-written sorts there.
- Merge and quick sort: on random input, 10x more data cost about 13x more time each step (merge: 1.26 ms, 16.4 ms,
  214 ms), as expected for n log n. They do not care much whether the input is sorted.
  At n = 10,000 random, insertion sort was about 100x slower than merge sort.
- `sorted()` is about 17x to over 250x faster than our merge and quick sort even though they have the same complexity,
  because it runs in C. On sorted and reversed data it is almost instant (0.49 ms and 0.64 ms at n = 100,000),
  since Timsort detects existing runs and does O(n) work. On random data it needed 12.4 ms, the n log n case.
- Merge and quick were within about 1.6x of each other. Merge was a little faster on sorted and reversed
  data in this run; they tied on random data.

## Conclusion
Use the built-in `sorted()` in real code. Among hand-written sorts, merge sort and randomised quicksort scale
well. Insertion sort is only good for tiny or almost sorted inputs. Measured growth matched the theory.

## Limitations
One machine, one language, best-of-3 timings, one random seed. Insertion sort was not measured at n = 100,000.
Pure-Python constants hide differences (cache behaviour) that matter in C/C++.
