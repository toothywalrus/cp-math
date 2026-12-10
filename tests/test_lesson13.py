"""Lesson 13: the answers to "Try it yourself", by search or with Python's
pow."""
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

    def test_3_linear_congruence(self):
        self.assertEqual([x for x in range(26) if 7 * x % 26 == 3], [19])
        self.assertEqual(pow(7, -1, 26), 15)

    def test_4_fermat_mod_10(self):
        rows = [(a, pow(a, 8, 10), pow(a, -1, 10)) for a in range(10) if any(a * x % 10 == 1 for x in range(10))]
        self.assertEqual(rows, [(1, 1, 1), (3, 1, 7), (7, 1, 3), (9, 1, 9)])
        self.assertEqual([a for a, f, inv in rows if f == inv], [1, 9])

    def test_5_self_inverse(self):
        for p in primes_up_to(3000):
            self.assertEqual([a for a in range(1, p) if a * a % p == 1], sorted({1, p - 1}), p)



if __name__ == "__main__":
    unittest.main()
