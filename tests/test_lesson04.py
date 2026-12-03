"""Lesson 4: the answers to "Try it yourself", each checked by brute force
or a direct check where that is possible."""
import math
import unittest

from cpmath.trial_division import count_trial_divisions, factorize, primes_by_trial


def spf(n):
    """Smallest prime factor by plain search (n >= 2)."""
    return next(d for d in range(2, n + 1) if n % d == 0)


class TestExercises(unittest.TestCase):
    def test_1_9991(self):
        self.assertEqual(spf(9991), 97)
        self.assertEqual(9991, 97 * 103)
        tried = [2] + list(range(3, 98, 2))       # the d the loop tries up to 97
        self.assertEqual(len(tried), 49)
        self.assertTrue(all(9991 % d for d in tried[:-1]))

    def test_2_1000003(self):
        self.assertEqual(spf(1000003), 1000003)
        self.assertEqual(math.isqrt(1000003), 1000)
        self.assertEqual(count_trial_divisions(1000003), 1 + len(range(3, 1001, 2)))
        self.assertEqual(count_trial_divisions(1000003), 500)

    def test_3_most_distinct_primes(self):
        primes = primes_by_trial(100)
        self.assertEqual(math.prod(primes[:7]), 510510)
        self.assertGreater(math.prod(primes[:8]), 10 ** 6)
        # nothing smaller than 510510 has 7 distinct prime factors
        omega = [0] * 510511
        for p in primes_by_trial(510510):
            for m in range(p, 510511, p):
                omega[m] += 1
        self.assertEqual(omega.index(7), 510510)
        self.assertEqual(max(omega), 7)

    def test_4_no_small_factor(self):
        # n with no prime factor <= cube root of n has at most two prime
        # factors, counted with multiplicity
        for n in range(2, 60000):
            f = factorize(n)
            if f[0][0] ** 3 > n:
                self.assertLessEqual(sum(e for _, e in f), 2, n)

    def test_5_divisors_of_360(self):
        self.assertEqual(sum(1 for d in range(1, 361) if 360 % d == 0), 24)

    def test_6_overflowing_range(self):
        lo = 46340 ** 2
        self.assertEqual(lo, 2147395600)
        self.assertGreater(46341 ** 2, 2 ** 31 - 1)
        # primes in [lo, 2**31 - 1]: no prime factor up to 46340
        primes = primes_by_trial(46340)
        count = sum(1 for n in range(lo, 2 ** 31) if all(n % p for p in primes))
        self.assertEqual(count, 4085)


if __name__ == "__main__":
    unittest.main()
