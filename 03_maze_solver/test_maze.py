import unittest
from maze import generate, bfs, dfs

FIXED = [
    "#######",
    "#S    #",
    "# ### #",
    "# # # #",
    "# # #E#",
    "#     #",
    "#######",
]
NO_PATH = ["#####", "#S#E#", "#####"]


class T(unittest.TestCase):
    def valid(self, m, p):
        self.assertEqual(m[p[0][0]][p[0][1]], "S")
        self.assertEqual(m[p[-1][0]][p[-1][1]], "E")
        for (r1, c1), (r2, c2) in zip(p, p[1:]):
            self.assertEqual(abs(r1 - r2) + abs(c1 - c2), 1)
            self.assertNotEqual(m[r2][c2], "#")

    def test_fixed_maze_shortest(self):
        p, _ = bfs(FIXED)
        self.valid(FIXED, p)
        self.assertEqual(len(p) - 1, 7)     # by hand: 4 steps right along row 1, then 3 steps down column 5
        q, _ = dfs(FIXED)
        self.valid(FIXED, q)

    def test_no_path(self):
        self.assertIsNone(bfs(NO_PATH)[0])
        self.assertIsNone(dfs(NO_PATH)[0])

    def test_generated_mazes(self):
        for seed in range(15):
            for loops in (0.0, 0.2):
                m = generate(12, 9, seed, loops)
                b, _ = bfs(m); d, _ = dfs(m)
                self.valid(m, b); self.valid(m, d)
                self.assertLessEqual(len(b), len(d))
                if loops == 0.0:
                    self.assertEqual(len(b), len(d))  # perfect maze: unique path


if __name__ == "__main__":
    unittest.main()
