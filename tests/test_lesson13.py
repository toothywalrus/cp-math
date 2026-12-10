"""Lesson 13: the answers to "Try it yourself", by search or with Python's
pow."""
import math
import unittest

from cpmath.sieve import primes_up_to

MOD = 10 ** 9 + 7


class TestExercises(unittest.TestCase):
    def test_1_inverse_of_23(self):
        self.assertEqual([x for x in range(100) if 23 * x % 100 == 1], [87])

    def test_2_units_mod_12(self):
        units = [a for a in range(12) if any(a * x % 12 == 1 for x in range(12))]
        self.assertEqual(units, [1, 5, 7, 11])
        self.assertTrue(all(a * a % 12 == 1 for a in units))

    def test_3_fractions(self):
        half, third = pow(2, -1, MOD), pow(3, -1, MOD)
        self.assertEqual((half + third) % MOD, 5 * pow(6, -1, MOD) % MOD)
        self.assertEqual((half + third) % MOD, 833333340)

    def test_4_fermat_mod_10(self):
        self.assertEqual(pow(3, 8, 10), 1)
        self.assertNotEqual(3 * pow(3, 8, 10) % 10, 1)
        self.assertEqual(pow(3, -1, 10), 7)

    def test_5_self_inverse(self):
        for p in primes_up_to(3000):
            self.assertEqual([a for a in range(1, p) if a * a % p == 1], sorted({1, p - 1}), p)

    def test_6_needs_n_below_p(self):
        self.assertEqual(13 % 13, 0)
        self.assertEqual(math.gcd(13, 13), 13)


if __name__ == "__main__":
    unittest.main()
