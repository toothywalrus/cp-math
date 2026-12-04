"""Lesson 7: the smallest-prime-factor table and factoring with it, against
brute force and against lessons 4 to 6."""
import math
import random
import unittest

from cpmath.linear_sieve import linear_sieve
from cpmath.spf import (count_divisors_spf, distinct_primes_spf, factorize_spf,
                        spf_sieve, spf_table)
from cpmath.spf_trace import spf_trace
from cpmath.trial_division import factorize, smallest_prime_factor

SEED = 20261204


def brute_spf(m):
    return next(d for d in range(2, m + 1) if m % d == 0)


class TestTable(unittest.TestCase):
    def test_every_small_n(self):
        for n in range(0, 301):
            want = list(range(min(n + 1, 2))) + [brute_spf(m) for m in range(2, n + 1)]
            self.assertEqual(spf_sieve(n), want, n)
            self.assertEqual(list(spf_table(n)), want, n)

    def test_against_lessons_4_and_6(self):
        n = 10 ** 6
        a, b, (lp, _) = spf_sieve(n), spf_table(n), linear_sieve(n)
        self.assertEqual(a[2:], lp[2:])
        self.assertEqual(list(b[2:]), lp[2:])
        rng = random.Random(SEED)
        for _ in range(3000):
            m = rng.randint(2, n)
            self.assertEqual(a[m], smallest_prime_factor(m), m)

    def test_table_type(self):
        self.assertEqual(spf_table(10).itemsize, 4)


class TestFactorize(unittest.TestCase):
    def test_every_x_against_trial_division(self):
        n = 10 ** 5
        spf = spf_table(n)
        for x in range(1, n + 1):
            f = factorize_spf(x, spf)
            self.assertEqual(f, factorize(x), x)
            self.assertEqual(distinct_primes_spf(x, spf), [p for p, _ in f], x)
            self.assertEqual(count_divisors_spf(x, spf), math.prod(e + 1 for _, e in f), x)
            # the number of divisions is Omega(x) <= log2(x)
            self.assertLessEqual(sum(e for _, e in f), x.bit_length() - 1, x)

    def test_random_large(self):
        n = 10 ** 7
        spf = spf_table(n)
        rng = random.Random(SEED)
        for _ in range(2000):
            x = rng.randint(1, n)
            self.assertEqual(factorize_spf(x, spf), factorize(x), x)
        self.assertEqual(factorize_spf(9999991, spf), [(9999991, 1)])
        self.assertEqual(factorize_spf(2 ** 23, spf), [(2, 23)])

    def test_divisor_count_small(self):
        spf = spf_sieve(2000)
        for x in range(1, 2001):
            self.assertEqual(count_divisors_spf(x, spf), sum(1 for k in range(1, x + 1) if x % k == 0))


class TestTrace(unittest.TestCase):
    def test_trace(self):
        t = spf_trace(100, 90)
        self.assertEqual(t["factors"], [2, 3, 3, 5])
        labels = t["frames"][-1]["labels"]
        for m in range(2, 101):
            if brute_spf(m) != m:
                self.assertEqual(labels[str(m)], str(brute_spf(m)))
            else:
                self.assertNotIn(str(m), labels)


if __name__ == "__main__":
    unittest.main()
