"""Lesson 18: the answers to "Try it yourself", on exact integers."""
import math
import unittest
from itertools import permutations


class TestExercises(unittest.TestCase):
    def test_1(self):
        self.assertEqual([math.factorial(k) % 7 for k in range(7)], [1, 1, 2, 6, 3, 1, 6])
        self.assertEqual([pow(math.factorial(k), -1, 7) for k in range(7)], [1, 1, 4, 6, 5, 1, 6])

    def test_2_wilson(self):
        for p in (2, 3, 5, 7, 11, 13, 101, 997):
            self.assertEqual(math.factorial(p - 1) % p, p - 1)

    def test_3(self):
        for p in (3, 5, 7, 13, 101):
            self.assertEqual([math.comb(p - 1, k) % p for k in range(p)],
                             [1 if k % 2 == 0 else p - 1 for k in range(p)])

    def test_4(self):
        self.assertEqual(len(set(permutations("bookkeeper"))), 151200)
        self.assertEqual(math.factorial(10) // (math.factorial(2) ** 2 * math.factorial(3)), 151200)

    def test_5(self):
        self.assertEqual(math.comb(10, 3) % 7, 1)
        self.assertEqual(math.factorial(10) % 7, 0)


if __name__ == "__main__":
    unittest.main()
