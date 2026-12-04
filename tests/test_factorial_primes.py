"""Lesson 10: Legendre's formula and what is built on it, against exact
factorials and binomials computed with Python's big integers."""
import math
import random
import unittest

from cpmath.factorial_primes import (binomial_exponent, carries, digit_sum,
                                     factorial_divisible, factorial_factorization, legendre,
                                     legendre_digits, smallest_factorial_multiple,
                                     trailing_zeros)
from cpmath.legendre_trace import legendre_trace
from cpmath.sieve import primes_up_to

SEED = 20261204
PRIMES = primes_up_to(400)


def valuation(x, p):
    """The exponent of p in the integer x > 0, by dividing."""
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def zeros(x, base):
    k = 0
    while x % base == 0:
        x //= base
        k += 1
    return k


class TestLegendre(unittest.TestCase):
    def test_against_exact_factorials(self):
        # every n <= 300 and every prime p <= 400, on n! itself
        for n in range(0, 301):
            f = math.factorial(n)
            for p in PRIMES:
                self.assertEqual(legendre(n, p), valuation(f, p), (n, p))
                self.assertEqual(legendre_digits(n, p), legendre(n, p), (n, p))

    def test_sum_of_valuations(self):
        # the exponent in n! is the sum over k <= n of the exponent in k
        for p in (2, 3, 5, 7, 97):
            total = 0
            for n in range(1, 5001):
                total += valuation(n, p)
                self.assertEqual(legendre(n, p), total, (n, p))

    def test_digit_form_large(self):
        rng = random.Random(SEED)
        for _ in range(2000):
            n = rng.randint(0, 10 ** 18)
            p = rng.choice(PRIMES)
            want = sum(n // p ** k for k in range(1, 64) if p ** k <= n)
            self.assertEqual(legendre(n, p), want, (n, p))
            self.assertEqual(legendre_digits(n, p), want, (n, p))
        self.assertEqual(digit_sum(100, 3), 4)

    def test_factorization(self):
        for n in range(0, 200):
            f = factorial_factorization(n)
            self.assertEqual(math.prod(p ** e for p, e in f), math.factorial(n), n)


class TestBuiltOnIt(unittest.TestCase):
    def test_trailing_zeros(self):
        for n in range(0, 301):
            f = math.factorial(n)
            for base in range(2, 37):
                self.assertEqual(trailing_zeros(n, base), zeros(f, base), (n, base))

    def test_divisible(self):
        rng = random.Random(SEED)
        for _ in range(3000):
            n, m = rng.randint(0, 60), rng.randint(1, 10 ** 6)
            self.assertEqual(factorial_divisible(n, m), math.factorial(n) % m == 0, (n, m))

    def test_smallest_multiple(self):
        for m in range(1, 3001):
            n, f = 1, 1                 # f = n!
            while f % m:
                n += 1
                f *= n
            self.assertEqual(smallest_factorial_multiple(m), n, m)
        self.assertEqual(smallest_factorial_multiple(7 ** 10), 63)

    def test_binomials_and_carries(self):
        # Kummer: the exponent of p in C(n, k) is the carries of k + (n - k)
        for n in range(0, 201):
            for k in range(0, n + 1):
                c = math.comb(n, k)
                for p in (2, 3, 5, 7, 13):
                    want = valuation(c, p)
                    self.assertEqual(binomial_exponent(n, k, p), want, (n, k, p))
                    self.assertEqual(carries(k, n - k, p), want, (n, k, p))


class TestTrace(unittest.TestCase):
    def test_trace(self):
        t = legendre_trace(50, [2, 5])
        self.assertEqual(t["totals"], {"2": 47, "5": 12})
        f = math.factorial(50)
        self.assertEqual(valuation(f, 2), 47)
        labels = t["frames"][-1]["labels"]          # the last prime, 5
        for m in range(1, 51):
            v = valuation(m, 5)
            self.assertEqual(labels.get(str(m)), f"5^{v}" if v else None, m)


if __name__ == "__main__":
    unittest.main()
