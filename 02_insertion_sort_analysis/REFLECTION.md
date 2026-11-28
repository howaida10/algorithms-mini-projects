# Reflection

What surprised me: how exactly the counts matched the formulas. 12,497,500 shifts for n = 5,000 reversed is
n(n-1)/2 to the digit, and the random case landed very close to n^2/4. Timing was noisier than counting, which is why
I used best-of-3 and counted operations too. (A first run with other programs running at the same time gave
nonsense times, so I re-ran sequentially.)

Next time: test nearly-sorted input with a few swapped items, try binary insertion sort, and find the crossover
size where insertion sort beats merge sort (useful for hybrid sorts).
