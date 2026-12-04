"""Lesson 6: the linear sieve and the multiplicative functions it computes,
against brute force and against lessons 4 and 5."""
import math
import random
import unittest

from cpmath.linear_sieve import (divisor_counts, divisor_sums, linear_sieve,
                                 linear_sieve_counts, mobius_sieve, multiplicative,
                                 omega_sieve, phi_sieve)
from cpmath.linear_sieve_trace import linear_sieve_trace
from cpmath.sieve import primes_up_to
from cpmath.trial_division import factorize, primes_by_trial, smallest_prime_factor

SEED = 20261204
LIMIT = 2000


def brute_spf(m):
    return next(d for d in range(2, m + 1) if m % d == 0)


def brute_mu(m):
    f = factorize(m)
    return 0 if any(e > 1 for _, e in f) else (-1) ** len(f)


class TestLinearSieve(unittest.TestCase):
    def test_every_small_n(self):
        for n in range(0, 301):
            lp, primes = linear_sieve(n)
            self.assertEqual(lp[:2], [0, 0][:n + 1], n)
            self.assertEqual(lp[2:], [brute_spf(m) for m in range(2, n + 1)], n)
            self.assertEqual(primes, [m for m in range(2, n + 1) if brute_spf(m) == m], n)

    def test_against_lessons_4_and_5(self):
        lp, primes = linear_sieve(10 ** 6)
        self.assertEqual(primes, primes_by_trial(10 ** 6))
        self.assertEqual(primes, primes_up_to(10 ** 6))
        rng = random.Random(SEED)
        for _ in range(3000):
            m = rng.randint(2, 10 ** 6)
            self.assertEqual(lp[m], smallest_prime_factor(m), m)

    def test_each_composite_written_once(self):
        # the loop of linear_sieve, with a counter per entry
        n = 5000
        lp, primes, times = [0] * (n + 1), [], [0] * (n + 1)
        for i in range(2, n + 1):
            if lp[i] == 0:
                lp[i] = i
                primes.append(i)
            for p in primes:
                if p > lp[i] or i * p > n:
                    break
                lp[i * p] = p
                times[i * p] += 1
                self.assertEqual(i, (i * p) // brute_spf(i * p))   # written by i = m // lp(m)
        for m in range(2, n + 1):
            self.assertEqual(times[m], 0 if brute_spf(m) == m else 1, m)

    def test_counts(self):
        for n in range(0, LIMIT, 7):
            writes, tests, largest = linear_sieve_counts(n)
            composites = sum(1 for m in range(2, n + 1) if brute_spf(m) != m)
            self.assertEqual(writes, composites, n)
            self.assertLessEqual(tests, writes + max(n - 1, 0), n)
            self.assertEqual(largest, 2 * n if n >= 2 else 0, n)


class TestMultiplicative(unittest.TestCase):
    def test_small_against_brute_force(self):
        n = LIMIT
        d, s = divisor_counts(n), divisor_sums(n)
        mu, phi, omega = mobius_sieve(n), phi_sieve(n), omega_sieve(n)
        self.assertEqual((d[0], s[0], mu[0], phi[0], omega[0]), (0, 0, 0, 0, 0))
        for m in range(1, n + 1):
            divs = [k for k in range(1, m + 1) if m % k == 0]
            self.assertEqual(d[m], len(divs), m)
            self.assertEqual(s[m], sum(divs), m)
            self.assertEqual(phi[m], sum(1 for k in range(1, m + 1) if math.gcd(k, m) == 1), m)
            self.assertEqual(mu[m], brute_mu(m), m)
            self.assertEqual(omega[m], len(factorize(m)), m)

    def test_large_against_factorization(self):
        n = 10 ** 5
        d, s = divisor_counts(n), divisor_sums(n)
        mu, phi, omega = mobius_sieve(n), phi_sieve(n), omega_sieve(n)
        rng = random.Random(SEED)
        for _ in range(2000):
            m = rng.randint(1, n)
            f = factorize(m)
            self.assertEqual(d[m], math.prod(e + 1 for _, e in f), m)
            self.assertEqual(s[m], math.prod((p ** (e + 1) - 1) // (p - 1) for p, e in f), m)
            self.assertEqual(mu[m], brute_mu(m), m)
            self.assertEqual(omega[m], len(f), m)
        for _ in range(100):
            m = rng.randint(1, n)
            self.assertEqual(phi[m], sum(1 for k in range(1, m + 1) if math.gcd(k, m) == 1), m)

    def test_general_form(self):
        n = 3000
        self.assertEqual(multiplicative(n, lambda p, e: p ** e), list(range(n + 1)))
        self.assertEqual(multiplicative(n, lambda p, e: p ** e - p ** (e - 1)), phi_sieve(n))
        self.assertEqual(multiplicative(n, lambda p, e: -1 if e == 1 else 0), mobius_sieve(n))
        self.assertEqual(multiplicative(0, lambda p, e: 1), [0])
        self.assertEqual(multiplicative(1, lambda p, e: 1), [0, 1])


class TestTrace(unittest.TestCase):
    def test_trace(self):
        t = linear_sieve_trace(50)
        self.assertEqual(t["primes"], primes_up_to(50))
        self.assertEqual(t["writes"], 50 - 1 - len(t["primes"]))
        labels = t["frames"][-1]["labels"]
        for m in range(2, 51):
            if brute_spf(m) != m:
                self.assertEqual(labels[str(m)], f"{m // brute_spf(m)}·{brute_spf(m)}")


if __name__ == "__main__":
    unittest.main()
