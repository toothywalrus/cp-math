"""Lesson 4: every function against brute force, on many inputs."""
import math
import random
import unittest

from cpmath.factor_trace import factor_trace
from cpmath.trial_division import (count_trial_divisions, divisors, factorize,
                                   factorize_with_primes, is_prime,
                                   is_prime_wheel, primes_by_trial,
                                   smallest_prime_factor)

SEED = 20261203
LIMIT = 5000


def brute_is_prime(n):
    return n >= 2 and all(n % d for d in range(2, n))


BRUTE = [brute_is_prime(n) for n in range(LIMIT)]


class TestPrimality(unittest.TestCase):
    def test_small_against_brute_force(self):
        for n in range(-5, LIMIT):
            expect = n >= 0 and BRUTE[n]
            self.assertEqual(is_prime(n), expect, n)
            self.assertEqual(is_prime_wheel(n), expect, n)

    def test_large_agree(self):
        rng = random.Random(SEED)
        for _ in range(1000):
            n = rng.randint(2, 10 ** 10)
            self.assertEqual(is_prime(n), is_prime_wheel(n), n)
            self.assertEqual(is_prime(n), smallest_prime_factor(n) == n, n)
        # squares of primes and products of two close primes, the hard cases
        for p, q in ((99991, 99991), (99989, 99991), (65521, 65537), (2, 2), (3, 3)):
            self.assertFalse(is_prime(p * q))
            self.assertFalse(is_prime_wheel(p * q))

    def test_known_primes(self):
        # from the C++ demo's search (largest prime below 10^k), checked here
        for p in (999999937, 9999999967, 999999999989, 2 ** 31 - 1):
            self.assertTrue(is_prime(p), p)
        self.assertFalse(is_prime(10 ** 9 - 1))

    def test_wheel_form(self):
        # every prime above 3 is 6k - 1 or 6k + 1
        for p in range(5, LIMIT):
            if BRUTE[p]:
                self.assertIn(p % 6, (1, 5))

    def test_division_count(self):
        for n in range(2, 3000):
            c = count_trial_divisions(n)
            if BRUTE[n] and n > 2:
                # one for 2, then each odd d from 3 with d*d <= n
                self.assertEqual(c, 1 + len(range(3, math.isqrt(n) + 1, 2)))
            self.assertLessEqual(c, 1 + math.isqrt(n) // 2 + 1)


class TestFactorize(unittest.TestCase):
    def test_small_against_brute_force(self):
        for n in range(1, LIMIT):
            f = factorize(n)
            self.assertEqual(math.prod(p ** e for p, e in f), n)
            ps = [p for p, _ in f]
            self.assertEqual(ps, sorted(set(ps)))
            self.assertTrue(all(BRUTE[p] for p in ps))
            self.assertTrue(all(e >= 1 for _, e in f))
            self.assertEqual(set(ps), {p for p in range(2, n + 1) if BRUTE[p] and n % p == 0})

    def test_large(self):
        rng = random.Random(SEED)
        primes = primes_by_trial(10 ** 5)
        for _ in range(300):
            n = rng.randint(1, 10 ** 10)
            f = factorize(n)
            self.assertEqual(math.prod(p ** e for p, e in f), n)
            self.assertTrue(all(is_prime(p) for p, _ in f))
            self.assertEqual(factorize_with_primes(n, primes), f)
        f = factorize(10 ** 18 - 1)
        self.assertEqual(f, [(3, 4), (7, 1), (11, 1), (13, 1), (19, 1), (37, 1), (52579, 1), (333667, 1)])

    def test_with_primes_needs_enough(self):
        with self.assertRaises(ValueError):
            factorize_with_primes(97 * 101, [2, 3, 5, 7])
        with self.assertRaises(ValueError):
            factorize_with_primes(97, [2, 3, 5, 7])          # isqrt(97) = 9 > 7
        self.assertEqual(factorize_with_primes(97, [2, 3, 5, 7, 11]), [(97, 1)])
        self.assertEqual(factorize_with_primes(61, [2, 3, 5, 7]), [(61, 1)])
        self.assertEqual(factorize_with_primes(1, []), [])


class TestDivisors(unittest.TestCase):
    def test_against_brute_force(self):
        for n in range(1, 3000):
            self.assertEqual(divisors(n), [d for d in range(1, n + 1) if n % d == 0])


class TestPrimesByTrial(unittest.TestCase):
    def test_against_brute_force(self):
        self.assertEqual(primes_by_trial(LIMIT), [n for n in range(LIMIT + 1) if n < LIMIT and BRUTE[n]])
        self.assertEqual(len(primes_by_trial(1000)), 168)
        self.assertEqual(primes_by_trial(1), [])


class TestTrace(unittest.TestCase):
    def test_trace(self):
        t = factor_trace(8730)
        self.assertEqual(t["factors"], factorize(8730))
        self.assertEqual(t["factors"], [(2, 1), (3, 2), (5, 1), (97, 1)])


if __name__ == "__main__":
    unittest.main()
