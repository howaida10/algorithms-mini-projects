"""Print the k most frequent words of a text file.

  python run.py                       # uses sample_text.txt, k=10
  python run.py --file book.txt -k 20
"""
import argparse
from topk import tokenize, count_words, top_k_heap


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default="sample_text.txt")
    ap.add_argument("-k", type=int, default=10)
    a = ap.parse_args()
    with open(a.file, encoding="utf-8") as f:
        words = tokenize(f.read())
    counts = count_words(words)
    print(f"{len(words)} words, {len(counts)} distinct. Top {a.k}:")
    for i, (w, c) in enumerate(top_k_heap(counts, a.k), 1):
        print(f"{i:>3}. {w:<15} {c}")


if __name__ == "__main__":
    main()
