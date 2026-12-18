"""Lesson 22: the answers to "Try it yourself", by enumeration."""
import math
import unittest
from itertools import product

from cpmath.mobius import mobius


class TestExercises(unittest.TestCase):
    def test_1(self):
        self.assertEqual([mobius(n) for n in (70, 84, 97, 2026)], [-1, 0, -1, 1])

    def test_2(self):
        free = [n for n in range(1, 101) if all(n % (d * d) for d in range(2, 11))]
        self.assertEqual(len(free), 61)
        self.assertEqual(sum(mobius(d) * (100 // (d * d)) for d in range(1, 11)), 61)

    def test_3(self):
        self.assertEqual(sum(math.gcd(a, b) == 2 for a in range(1, 21) for b in range(1, 31)), 95)

    def test_4(self):
        words = ["".join(w) for w in product("01", repeat=12)]
        self.assertEqual(sum(1 for w in words if not any(w == w[:d] * (12 // d) for d in (1, 2, 3, 4, 6))), 4020)

    def test_5(self):
        for a in range(1, 60):
            for b in range(1, 60):
                if math.gcd(a, b) == 1:
                    self.assertEqual(mobius(a * b), mobius(a) * mobius(b))
                elif mobius(a) and mobius(b):
                    self.assertNotEqual(mobius(a * b), mobius(a) * mobius(b))


if __name__ == "__main__":
    unittest.main()
