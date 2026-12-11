"""Lesson 18: factorial tables and binomial coefficients mod a prime against
math.factorial, math.comb and math.perm."""
import math
import random
import unittest

from cpmath.binomial import Binomials, factorial_tables
from cpmath.factorial_trace import factorial_trace
from cpmath.sieve import primes_up_to

MOD = 10 ** 9 + 7
SEED = 20261218


class TestTables(unittest.TestCase):
    def test_small_primes_full(self):
        # every prime p < 200, the largest table allowed (n = p - 1)
        for p in primes_up_to(200):
            fact, inv = factorial_tables(p - 1, p)
            for k in range(p):
                self.assertEqual(fact[k], math.factorial(k) % p)
                self.assertEqual(fact[k] * inv[k] % p, 1)

    def test_every_n_small_p(self):
        for p in (2, 3, 5, 7, 11, 13):
            for n in range(p):
                fact, inv = factorial_tables(n, p)
                self.assertEqual(len(fact), n + 1)
                self.assertEqual(inv, [pow(math.factorial(k), -1, p) for k in range(n + 1)])

    def test_large_modulus(self):
        fact, inv = factorial_tables(3000, MOD)
        for k in range(3001):
            self.assertEqual(fact[k], math.factorial(k) % MOD)
            self.assertEqual(inv[k], pow(math.factorial(k) % MOD, -1, MOD))

    def test_n_at_least_p(self):
        for p, n in ((7, 7), (7, 10), (2, 2), (13, 100)):
            with self.assertRaises(ValueError):
                factorial_tables(n, p)
        with self.assertRaises(ValueError):
            factorial_tables(-1, 7)


class TestBinomials(unittest.TestCase):
    def test_against_comb(self):
        # every n <= 300 and -2 <= k <= n + 2, mod 10**9 + 7
        B = Binomials(300, MOD)
        for n in range(301):
            for k in range(-2, n + 3):
                want = math.comb(n, k) % MOD if k >= 0 else 0
                self.assertEqual(B.C(n, k), want, (n, k))
                self.assertEqual(B.P(n, k), (math.perm(n, k) % MOD) if k >= 0 else 0)

    def test_small_primes(self):
        # every p < 60 and every 0 <= k <= n < p
        for p in primes_up_to(60):
            B = Binomials(p - 1, p)
            for n in range(p):
                for k in range(n + 1):
                    self.assertEqual(B.C(n, k), math.comb(n, k) % p)

    def test_random_large(self):
        rng = random.Random(SEED)
        B = Binomials(10 ** 5, MOD)
        for _ in range(200):
            n = rng.randint(0, 10 ** 5)
            k = rng.randint(0, n)
            self.assertEqual(B.C(n, k), math.comb(n, k) % MOD)

    def test_multinomial(self):
        rng = random.Random(SEED)
        B = Binomials(200, MOD)
        for _ in range(500):
            counts = [rng.randint(0, 30) for _ in range(rng.randint(1, 6))]
            exact = math.factorial(sum(counts))
            for c in counts:
                exact //= math.factorial(c)
            self.assertEqual(B.multinomial(counts), exact % MOD)

    def test_inverse(self):
        B = Binomials(5000, MOD)
        for k in range(1, 5001):
            self.assertEqual(B.inverse(k), pow(k, -1, MOD))


class TestPaths(unittest.TestCase):
    def test_grid_paths(self):
        # paths of right and up steps from (0, 0) to (a, b), counted step by
        # step, are C(a + b, a), here mod a prime through the tables
        B = Binomials(200, MOD)
        ways = [[1] * 101 for _ in range(101)]
        for a in range(1, 101):
            for b in range(1, 101):
                ways[a][b] = (ways[a - 1][b] + ways[a][b - 1]) % MOD
        for a in range(101):
            for b in range(101):
                self.assertEqual(ways[a][b], B.C(a + b, a))


class TestTrace(unittest.TestCase):
    def test_trace(self):
        t = factorial_trace(6, 13, 6, 2)
        self.assertEqual((t["fact"], t["inv_fact"]), tuple(map(list, factorial_tables(6, 13))))
        self.assertEqual(len(t["frames"]), 2 * 6 + 3)


if __name__ == "__main__":
    unittest.main()
