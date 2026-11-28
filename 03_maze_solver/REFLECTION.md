# Reflection

What surprised me: in a perfect maze BFS and DFS give identical paths, so the comparison only becomes interesting after
adding loops. At 20% loops the DFS path was 4.7x longer on 80x80 mazes. My first hand-made test expected 8 steps
for a small fixed maze; counting by hand showed the correct shortest path is 7, so the code was right and the test was wrong.

Next time: add A* with a Manhattan heuristic, animate the exploration order, and measure memory use of the queue vs the stack.
