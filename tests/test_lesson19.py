"""Lesson 19: the answers to "Try it yourself", by enumeration or on exact
integers."""
import math
import unittest
from itertools import product


class TestExercises(unittest.TestCase):
    def test_1(self):
        self.assertEqual(math.comb(10, 4) % 12, 6)
        self.assertEqual(math.factorial(4) % 12, 0)

    def test_2(self):
        self.assertEqual(sum(1 for x in product(range(11), repeat=3) if sum(x) == 10), 66)
        self.assertEqual(sum(1 for x in product(range(1, 11), repeat=3) if sum(x) == 10), 36)

    def test_3(self):
        self.assertEqual(sum(1 for x in product(range(1, 7), repeat=4) if list(x) == sorted(x)), 126)

    def test_4_hockey_stick(self):
        for n in range(60):
            for r in range(n + 1):
                self.assertEqual(sum(math.comb(i, r) for i in range(r, n + 1)), math.comb(n + 1, r + 1))

    def test_5(self):
        def heights(s):
            h, out = 0, []
            for x in s:
                h += x
                out.append(h)
            return out
        seqs = [s for s in product((1, -1), repeat=10) if sum(s) == 0]
        self.assertEqual(sum(1 for s in seqs if min(heights(s)) >= 0), 42)
        self.assertEqual(sum(1 for s in seqs if min(heights(s)[:-1]) > 0), 14)


if __name__ == "__main__":
    unittest.main()
