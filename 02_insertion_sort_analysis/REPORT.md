# Report: Empirical Analysis of Insertion Sort

## Problem
How does insertion sort behave as n grows, and why? (Lecture mini project: implement, experiment, analyze, report.)

## Method
`insertion_sort_counted` counts *comparisons* (each test of `a[j] > key`) and *shifts* (each move
`a[j+1] = a[j]`). It was run for n = 100, 250, 500, 1000, 2000, 3000, 4000, 5000 on sorted, reverse-sorted and
random (seeded) input. Running time is the best of 3 runs; results are checked against `sorted()`.
The same inputs were timed on merge sort for comparison. The code reproduces the lecture answer key:
[4,3,2,1] gives 6 comparisons and 6 shifts, [1,2,3,4] gives 3 comparisons and 0 shifts (unit tests).

## Complexity
- Best case (sorted): n-1 comparisons, 0 shifts, so Theta(n).
- Worst case (reversed): n(n-1)/2 comparisons and shifts, so Theta(n^2).
- Average case (random): about n^2/4 shifts, so Theta(n^2).
- Space: O(1) extra (in place; our Python version copies the input once).

## Experiments (from `results/insertion_results.csv`)
| input | n | comparisons | shifts | insertion (ms) | merge (ms) |
|---|---|---|---|---|---|
| sorted | 1,000 | 999 | 0 | 0.08 | 0.89 |
| sorted | 5,000 | 4,999 | 0 | 0.44 | 5.07 |
| reversed | 1,000 | 499,500 | 499,500 | 41.86 | 0.92 |
| reversed | 2,000 | 1,999,000 | 1,999,000 | 170.38 | 1.90 |
| reversed | 4,000 | 7,998,000 | 7,998,000 | 687.31 | 4.07 |
| reversed | 5,000 | 12,497,500 | 12,497,500 | 1076.07 | 5.22 |
| random | 1,000 | 259,331 | 258,340 | 22.54 | 1.29 |
| random | 2,000 | 1,010,785 | 1,008,794 | 91.63 | 2.79 |
| random | 5,000 | 6,171,144 | 6,166,153 | 580.12 | 7.75 |

Plots: `results/insertion_vs_curves.png` (runtime vs c*n and c*n^2, scaled to the n = 5,000 point),
`results/insertion_vs_merge.png`, `results/shifts.png`.

![curves](results/insertion_vs_curves.png)

## Analysis
- The counts match the formulas exactly: reversed input at n = 5,000 gives 12,497,500 = 5000*4999/2 shifts and
  comparisons; sorted input gives exactly n-1 = 4,999 comparisons and 0 shifts. Random input gave 6,166,153 shifts,
  within 1.3% of n^2/4 = 6,250,000.
- Runtime follows the counts. Doubling n from 2,000 to 4,000 multiplied the reversed time by 4.03 and the random
  time by 3.87 (quadratic predicts 4). Sorted input grew linearly and fits the O(n) curve; reversed and random
  input fit the O(n^2) curve and clearly miss the O(n) curve.
- Why shifts drive the cost: each shift is one memory move plus one comparison. The sorted case does none, so at
  n = 5,000 it took 0.44 ms against 1076 ms for reversed input (about 2,400x). Number of shifts = number of inversions.
- Against merge sort (random, n = 5,000): 580 ms vs 7.75 ms, about 75x slower for insertion sort.
  Insertion sort only wins on sorted input (0.44 ms vs 5.07 ms).

## Conclusion
Insertion sort is Theta(n) on sorted input and Theta(n^2) on reversed or random input, driven by the number of shifts.
It uses no extra memory, so it is good for small or nearly sorted data, and merge sort is far better for large random data.

## Limitations
Python timings include interpreter overhead; single machine; best-of-3; one random seed.
