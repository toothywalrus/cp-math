"""Lesson 20: Lucas's theorem against math.comb, and for n too large for
math.comb against Pascal's rule, Kummer's carries and the falling product."""
import math
import random
import unittest

from cpmath.factorial_primes import binomial_exponent, carries
from cpmath.lucas import (Lucas, base_digits, binomial_falling, binomial_lucas, binomial_squarefree,
                          nonzero_in_row)
from cpmath.lucas_trace import lucas_trace
from cpmath.trial_division import primes_by_trial

SQUAREFREE = [m for m in range(1, 106) if all(m % (d * d) for d in range(2, 11))]


class TestLucas(unittest.TestCase):
    def test_digits(self):
        for p in (2, 3, 7, 10):
            for n in range(2000):
                d = base_digits(n, p)
                self.assertEqual(sum(x * p ** i for i, x in enumerate(d)), n)
                self.assertTrue(all(0 <= x < p for x in d))
                self.assertTrue(len(d) == 1 or d[-1] > 0)

    def test_every_small_case(self):
        # every prime p < 30, every n <= 200, -2 <= k <= n + 2
        for p in primes_by_trial(29):
            L = Lucas(p)
            for n in range(201):
                for k in range(-2, n + 3):
                    want = math.comb(n, k) % p if k >= 0 else 0
                    self.assertEqual(L.C(n, k), want, (n, k, p))
                    self.assertEqual(binomial_lucas(n, k, p), want, (n, k, p))

    def test_random_against_comb(self):
        rng = random.Random(20)
        for p in (2, 3, 5, 7, 13, 97, 101, 997):
            L = Lucas(p)
            for _ in range(40):
                n = rng.randrange(20000)
                k = rng.randint(0, n)
                self.assertEqual(L.C(n, k), math.comb(n, k) % p)

    def test_large_n_small_k(self):
        # n near 10^18, where math.comb still answers for a small k
        rng = random.Random(21)
        for p in (2, 3, 5, 7, 101, 1009):
            L = Lucas(p)
            for _ in range(100):
                n, k = rng.randrange(10 ** 18), rng.randrange(60)
                self.assertEqual(L.C(n, k), math.comb(n, k) % p)

    def test_large_n_any_k(self):
        # Pascal's rule and Kummer's carries on random n, k up to 10^18
        rng = random.Random(22)
        for p in (2, 3, 5, 7, 101, 1009):
            L = Lucas(p)
            for _ in range(300):
                n = rng.randrange(1, 10 ** 18)
                # half the time every digit of k is at most n's, so C is not 0
                k = (sum(rng.randint(0, d) * p ** i for i, d in enumerate(base_digits(n, p)))
                     if rng.random() < 0.5 else rng.randint(1, n))
                self.assertEqual(L.C(n, k), (L.C(n - 1, k - 1) + L.C(n - 1, k)) % p)
                self.assertEqual(L.C(n, k) == 0, carries(k, n - k, p) > 0)

    def test_zero_iff_divisible(self):
        for p in (2, 3, 5, 7):
            L = Lucas(p)
            for n in range(150):
                for k in range(n + 1):
                    self.assertEqual(L.C(n, k) != 0, binomial_exponent(n, k, p) == 0)

    def test_no_tables(self):
        p = 10 ** 9 + 7
        rng = random.Random(23)
        for _ in range(200):
            n, k = rng.randrange(10 ** 18), rng.randrange(100)
            self.assertEqual(binomial_lucas(n, k, p), math.comb(n, k) % p)
        for p in (2, 3, 5, 13, 31):
            for n in range(p):
                for k in range(-1, n + 2):
                    self.assertEqual(binomial_falling(n, k, p), math.comb(n, k) % p if k >= 0 else 0)

    def test_squarefree(self):
        # every squarefree m <= 105 and every n <= 40
        for m in SQUAREFREE:
            for n in range(41):
                for k in range(n + 1):
                    self.assertEqual(binomial_squarefree(n, k, m), math.comb(n, k) % m, (n, k, m))
        for m in (4, 12, 10 ** 9):
            self.assertRaises(ValueError, binomial_squarefree, 5, 2, m)

    def test_digits_fail_for_composite_m(self):
        # the digit product is not C(n, k) mod m for m composite: the smallest n that shows it
        def by_digits(n, k, m):
            r = 1
            while k:
                r = r * math.comb(n % m, k % m) % m
                n, k = n // m, k // m
            return r
        for m in (4, 6, 8, 9, 10):
            self.assertTrue(any(by_digits(n, k, m) != math.comb(n, k) % m
                                for n in range(2 * m + 1) for k in range(n + 1)), m)

    def test_nonzero_in_row(self):
        for p in (2, 3, 5, 7):
            for n in range(200):
                self.assertEqual(nonzero_in_row(n, p), sum(math.comb(n, k) % p != 0 for k in range(n + 1)))

    def test_nonzero_in_triangle(self):
        # the first p^e rows hold (p (p + 1) / 2)^e entries not divisible by p
        for p, e in ((2, 8), (3, 5), (5, 3), (7, 3)):
            self.assertEqual(sum(nonzero_in_row(n, p) for n in range(p ** e)), (p * (p + 1) // 2) ** e)

    def test_bits(self):
        for n in range(256):
            for k in range(n + 1):
                self.assertEqual(math.comb(n, k) % 2 == 1, n & k == k)

    def test_binomial_theorem_mod_p(self):
        # (1 + X)^p == 1 + X^p (mod p), coefficient by coefficient
        for p in primes_by_trial(199):
            self.assertTrue(all(math.comb(p, i) % p == 0 for i in range(1, p)))

    def test_trace(self):
        t = lucas_trace(7, 2026, [505, 508])
        self.assertEqual(t["results"], [6, 0])
        self.assertEqual(len(t["frames"]), 1 + 4 + 1 + 1)


if __name__ == "__main__":
    unittest.main()
