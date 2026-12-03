"""Lesson 2: the answers to "Try it yourself", each checked independently
of the function the lesson asks you to use where that is possible."""
import math
import unittest
from fractions import Fraction

from cpmath.division import count_congruent, count_multiples, trunc_div, trunc_mod

LLONG_MAX = 2 ** 63 - 1


class TestExercises(unittest.TestCase):
    def test_1_signs(self):
        self.assertEqual((17 // -5, 17 % -5, -17 // 5, -17 % 5), (-4, -3, -4, 3))
        self.assertEqual(trunc_div(-17, 5), math.trunc(Fraction(-17, 5)))
        self.assertEqual((trunc_div(-17, 5), trunc_mod(-17, 5)), (-3, -2))

    def test_2_multiples_in_symmetric_range(self):
        self.assertEqual(sum(1 for x in range(-100, 101) if x % 7 == 0), 29)
        self.assertEqual(count_multiples(-100, 100, 7), 29)
        self.assertEqual(sum(1 for x in range(-100, 101) if x % 7 == 3), 28)
        self.assertEqual(count_congruent(-100, 100, 3, 7), 28)
        hits = [x for x in range(-100, 101) if x % 7 == 3]
        self.assertEqual((hits[0], hits[-1]), (-95, 94))
        self.assertEqual((100 // 7, -101 // 7), (14, -15))

    def test_3_six_or_ten(self):
        n = 10 ** 18
        ans = n // 6 + n // 10 - n // 30
        self.assertEqual(ans, 233333333333333333)
        # the same formula against brute force on small n
        for m in range(0, 2000):
            self.assertEqual(m // 6 + m // 10 - m // 30,
                             sum(1 for x in range(1, m + 1) if x % 6 == 0 or x % 10 == 0))

    def test_4_ceiling_identity(self):
        for a in range(-200, 201):
            for b in range(1, 40):
                self.assertEqual((a - 1) // b + 1, math.ceil(Fraction(a, b)))

    def test_5_squares_in_range(self):
        lo, hi = 10 ** 17, 10 ** 18
        self.assertEqual(math.isqrt(hi) - math.isqrt(lo - 1), 683772234)
        # first and last square in the range
        self.assertEqual(math.isqrt(lo - 1), 316227766)
        self.assertLess(316227766 ** 2, lo)
        self.assertGreaterEqual(316227767 ** 2, lo)
        self.assertEqual(10 ** 9 * 10 ** 9, hi)
        self.assertEqual(10 ** 9 - 316227767 + 1, 683772234)

    def test_6_cpp_mod_fix(self):
        for a in range(-100, 101):
            for b in range(1, 30):
                self.assertEqual(trunc_mod(trunc_mod(a, b) + b, b), a % b)
        # the overflow: with b > 2**62 the sum a % b + b can exceed LLONG_MAX
        a, b = 2 ** 62 + 1, 2 ** 62 + 2
        self.assertGreater(trunc_mod(a, b) + b, LLONG_MAX)
        # and with b <= 2**62 it cannot: |a % b| < b, so the sum is < 2b <= 2**63
        self.assertLessEqual(2 * 2 ** 62 - 1, LLONG_MAX)


if __name__ == "__main__":
    unittest.main()
