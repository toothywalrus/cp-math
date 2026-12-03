"""Lesson 1: the answers to "Try it yourself", each checked independently
of the function the lesson asks you to use."""
import math
import unittest
from functools import reduce

from cpmath.gcd import euclid_steps, ext_gcd, fib, gcd, lcm, solve_linear


class TestExercises(unittest.TestCase):
    def test_1_gcd_by_hand(self):
        steps = euclid_steps(1517, 1073)
        self.assertEqual([(q, r) for _, _, q, r in steps],
                         [(1, 444), (2, 185), (2, 74), (2, 37), (2, 0)])
        self.assertEqual(math.gcd(1517, 1073), 37)
        self.assertEqual((1517 // 37, 1073 // 37), (41, 29))

    def test_2_bezout(self):
        self.assertEqual(ext_gcd(1517, 1073), (37, -12, 17))
        for k in range(-50, 51):
            self.assertEqual(1517 * (-12 + 29 * k) + 1073 * (17 - 41 * k), 37)

    def test_3_twelve_steps(self):
        first = next((a, b) for a in range(2, 1000) for b in range(1, a)
                     if len(euclid_steps(a, b)) == 12)
        self.assertEqual(first, (377, 233))
        self.assertEqual(first, (fib(14), fib(13)))

    def test_4_nonnegative_solutions(self):
        brute = [(x, y) for x in range(0, 51) for y in range(0, 34) if 14 * x + 21 * y == 700]
        self.assertEqual(len(brute), 17)
        self.assertEqual((brute[0], brute[-1]), ((2, 32), (50, 0)))
        x0, y0, dx, dy = solve_linear(14, 21, 700)
        self.assertEqual((x0, y0, dx, dy), (2, 32, 3, 2))
        self.assertIsNone(solve_linear(14, 21, 701))
        self.assertFalse(any(14 * x + 21 * y == 701 for x in range(0, 51) for y in range(0, 34)))

    def test_5_lcm_of_one_to_n(self):
        self.assertEqual(reduce(lcm, range(1, 21)), 232792560)
        self.assertTrue(all(232792560 % k == 0 for k in range(1, 21)))
        self.assertLess(reduce(lcm, range(1, 43)), 2 ** 63)
        self.assertGreaterEqual(reduce(lcm, range(1, 44)), 2 ** 63)

    def test_6_mersenne_gcd(self):
        for m in range(1, 61):
            for n in range(1, 61):
                self.assertEqual(gcd(2 ** m - 1, 2 ** n - 1), 2 ** gcd(m, n) - 1)
                # the hint: (2^m - 1) mod (2^n - 1) = 2^(m mod n) - 1
                self.assertEqual((2 ** m - 1) % (2 ** n - 1), 2 ** (m % n) - 1)


if __name__ == "__main__":
    unittest.main()
