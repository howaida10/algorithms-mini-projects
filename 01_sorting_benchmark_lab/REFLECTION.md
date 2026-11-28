# Reflection

What surprised me: the built-in `sorted()` on already sorted data took 0.49 ms for 100,000 numbers, about 250x faster
than my merge sort on the same data. Same big-O on random data, completely different constant, and a smart
best case. Also, insertion sort beat merge and quick sort on sorted input.

Next time: add a hybrid (merge sort that switches to insertion sort for small pieces), run several seeds and report
the spread, and repeat the test in C++ to see the cache effects.
