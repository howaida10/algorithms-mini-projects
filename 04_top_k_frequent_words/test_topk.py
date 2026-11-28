import random, unittest
from collections import Counter
from topk import tokenize, count_words, top_k_heap, top_k_sort


class T(unittest.TestCase):
    def test_small(self):
        words = tokenize("The cat and the dog and THE bird. A cat!")
        self.assertEqual(top_k_heap(count_words(words), 3), [("the", 3), ("and", 2), ("cat", 2)])

    def test_matches_sort_on_random(self):
        r = random.Random(5)
        for _ in range(50):
            c = Counter(r.choices([f"w{i}" for i in range(40)], k=300))
            for k in (0, 1, 5, 40, 100):
                self.assertEqual(top_k_heap(c, k), top_k_sort(c, k))

    def test_k_larger_than_vocab(self):
        self.assertEqual(len(top_k_heap(Counter("a b c".split()), 10)), 3)


if __name__ == "__main__":
    unittest.main()
