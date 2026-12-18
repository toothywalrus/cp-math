"""Lesson 21: the answers to "Try it yourself", by enumeration."""
import math
import unittest
from itertools import permutations, product

from cpmath.inclusion_exclusion import derangements


class TestExercises(unittest.TestCase):
    def test_1(self):
        self.assertEqual(sum(1 for x in range(1, 101) if x % 4 == 0 or x % 6 == 0), 33)

    def test_2(self):
        self.assertEqual(sum(1 for x in range(1, 1001) if all(x % p for p in (2, 3, 5, 7))), 228)

    def test_3(self):
        for n in range(8):
            for k in range(n + 1):
                count = sum(1 for p in permutations(range(n)) if sum(p[i] == i for i in range(n)) == k)
                self.assertEqual(count, math.comb(n, k) * derangements(n - k))

    def test_4(self):
        # exactly: |D_n - n!/e| < 1/2, with 1/e between two partial sums of its series
        from fractions import Fraction
        s = sum(Fraction((-1) ** j, math.factorial(j)) for j in range(80))
        for n in range(1, 60):
            self.assertLess(abs(derangements(n) - math.factorial(n) * s), Fraction(1, 2))

    def test_5(self):
        self.assertEqual(sum(1 for x in product(range(7), repeat=4) if sum(x) == 20), 35)


if __name__ == "__main__":
    unittest.main()
