import random, unittest
from sorts import ALGORITHMS


class SortTests(unittest.TestCase):
    def test_all_algorithms(self):
        rng = random.Random(1)
        cases = [[], [1], [2, 1], list(range(50)), list(range(50, 0, -1)),
                 [5] * 30, [rng.randint(-100, 100) for _ in range(500)]]
        for name, fn in ALGORITHMS.items():
            for c in cases:
                self.assertEqual(fn(c), sorted(c), name)

    def test_input_not_mutated(self):
        for fn in ALGORITHMS.values():
            a = [3, 1, 2]
            fn(a)
            self.assertEqual(a, [3, 1, 2])


if __name__ == "__main__":
    unittest.main()
