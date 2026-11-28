import random, unittest
from insertion import insertion_sort_counted, merge_sort


class T(unittest.TestCase):
    def test_answer_key_examples(self):
        # from the lecture answer key
        self.assertEqual(insertion_sort_counted([4, 3, 2, 1]), ([1, 2, 3, 4], 6, 6))
        self.assertEqual(insertion_sort_counted([1, 2, 3, 4]), ([1, 2, 3, 4], 3, 0))

    def test_formulas(self):
        n = 200
        _, c, s = insertion_sort_counted(range(n, 0, -1))
        self.assertEqual(s, n * (n - 1) // 2)
        self.assertEqual(c, n * (n - 1) // 2)
        _, c, s = insertion_sort_counted(range(n))
        self.assertEqual((c, s), (n - 1, 0))

    def test_random_correct(self):
        r = random.Random(3)
        a = [r.randint(0, 50) for _ in range(300)]
        self.assertEqual(insertion_sort_counted(a)[0], sorted(a))
        self.assertEqual(merge_sort(a), sorted(a))


if __name__ == "__main__":
    unittest.main()
