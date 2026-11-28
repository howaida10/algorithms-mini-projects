# Reflection

What surprised me: the library `Counter.most_common` beat my own heap code by about 3x, and for k = 10,000 even a plain
full sort beat my heap. The big-O only says which method scales better when k is small; constants and implementation language matter.
Getting deterministic tie-breaking inside a min-heap also needed a small helper class that reverses string order.

Next time: run on a real book from Project Gutenberg, add a streaming version that updates counts online, and try
the quickselect approach (O(m) average) for comparison.
