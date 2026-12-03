"""Lesson 3: the answers to "Try it yourself", each checked by brute force
over the subarrays or the elements, not by the functions the lesson asks
you to use."""
import math
import unittest
from functools import reduce


def g(nums):
    return reduce(math.gcd, nums, 0)


class TestExercises(unittest.TestCase):
    def test_1_remove_one(self):
        a = [18, 30, 42, 105, 70]
        self.assertEqual([g(a[:i]) for i in range(6)], [0, 18, 6, 6, 3, 1])
        self.assertEqual([g(a[i:]) for i in range(6)], [1, 1, 7, 35, 70, 0])
        without = [g(a[:i] + a[i + 1:]) for i in range(5)]
        self.assertEqual(without, [1, 1, 1, 2, 3])
        self.assertEqual(max(without), 3)
        self.assertEqual(a[without.index(3)], 70)

    def test_2_shifted(self):
        a = [7, 19, 31, 55]
        self.assertEqual(g([v + 5 for v in a]), 12)
        self.assertEqual(sum(1 for x in range(1, 101) if g([v + x for v in a]) > 1), 67)

    def test_3_count(self):
        a = [2, 4, 6, 3, 9, 27]
        subs = [a[l:r + 1] for l in range(len(a)) for r in range(l, len(a))]
        self.assertEqual(sum(1 for s in subs if g(s) == 3), 6)

    def test_4_runs_at_bound(self):
        a = [1, 2, 4, 8, 16]
        self.assertEqual(len({g(a[l:]) for l in range(5)}), 5)

    def test_5_all_congruent(self):
        a = [100, 37, 64, 163]
        best = max(m for m in range(2, 200) if len({v % m for v in a}) == 1)
        self.assertEqual(best, 9)

    def test_6_shortest(self):
        a = [6, 10, 15, 12, 20, 18]
        lengths = [r - l + 1 for l in range(len(a)) for r in range(l, len(a))
                   if g(a[l:r + 1]) == 1]
        self.assertEqual(min(lengths), 3)


if __name__ == "__main__":
    unittest.main()
