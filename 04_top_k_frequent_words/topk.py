"""Top-K frequent words using a min-heap of size k (O(n log k)), plus two reference methods."""
import heapq
import re
from collections import Counter

WORD_RE = re.compile(r"[a-z']+")


def tokenize(text):
    return WORD_RE.findall(text.lower())


def count_words(words):
    return Counter(words)


def top_k_heap(counts, k):
    """Keep a min-heap of the k best (count, word) pairs seen so far. O(m log k) for m distinct words.

    Ties are broken alphabetically so the output is deterministic: higher count first, then A-Z.
    The heap key is (count, reversed-alphabetical) so the 'worst' kept item sits at the root.
    """
    if k <= 0:
        return []
    heap = []  # entries: (count, _Rev(word)); smallest = lowest count, alphabetically last
    for word, c in counts.items():
        item = (c, _Rev(word))
        if len(heap) < k:
            heapq.heappush(heap, item)
        elif item > heap[0]:
            heapq.heapreplace(heap, item)
    best = sorted(heap, reverse=True)
    return [(r.word, c) for c, r in best]


class _Rev:
    """Wrapper that reverses string ordering, so alphabetically-later words rank lower on ties."""
    __slots__ = ("word",)

    def __init__(self, word):
        self.word = word

    def __lt__(self, other):
        return self.word > other.word

    def __gt__(self, other):
        return self.word < other.word

    def __eq__(self, other):
        return self.word == other.word

    def __le__(self, other):
        return self.word >= other.word

    def __ge__(self, other):
        return self.word <= other.word


def top_k_sort(counts, k):
    """Baseline: sort every distinct word, O(m log m)."""
    return sorted(((w, c) for w, c in counts.items()), key=lambda x: (-x[1], x[0]))[:k]


def top_k_most_common(counts, k):
    """Library method (Counter.most_common uses heapq.nlargest when k is given). Tie order may differ."""
    return counts.most_common(k)
