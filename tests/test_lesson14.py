"""Lesson 14: the answers to "Try it yourself", by gcd counts or on exact
integers."""
import math
import unittest

from cpmath.totient import totient_sieve


def phi_by_gcd(n):
    return sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)


class TestExercises(unittest.TestCase):
    def test_1_phi_360(self):
        self.assertEqual(phi_by_gcd(360), 96)

    def test_2_odd_phi(self):
        self.assertEqual([n for n in range(1, 3001) if phi_by_gcd(n) % 2], [1, 2])

    def test_3_last_two_digits(self):
        self.assertEqual(pow(2, 10 ** 10, 100), 76)
        self.assertEqual(pow(2, 10 ** 10 % 40 + 40, 100), 76)
        self.assertEqual(pow(2, 10 ** 10 % 40, 100), 1)        # the plain reduction is wrong

    def test_4_phi_equals_12(self):
        # phi(n) >= sqrt(n / 2), so phi(n) = 12 needs n <= 288; search well past that
        ph = totient_sieve(10 ** 5)
        self.assertTrue(all(2 * ph[n] ** 2 >= n for n in range(1, 10 ** 5 + 1)))
        self.assertEqual([n for n in range(1, 2001) if phi_by_gcd(n) == 12], [13, 21, 26, 28, 36, 42])

    def test_5_tower_of_3s(self):
        self.assertEqual(3 ** 27, 7625597484987)
        self.assertEqual(pow(3, 3 ** 27, 10), 7)


if __name__ == "__main__":
    unittest.main()
