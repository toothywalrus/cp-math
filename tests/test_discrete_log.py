"""Lesson 17: orders, primitive roots and discrete logarithms against
brute force."""
import math
import random
import unittest

from cpmath.bsgs_trace import bsgs_trace
from cpmath.discrete_log import (discrete_log, discrete_log_coprime, has_primitive_root,
                                 is_primitive_root, order, order_naive, primitive_root)
from cpmath.sieve import primes_up_to
from cpmath.totient import phi

SEED = 20261217


def search_log(a, b, m):
    """The smallest x >= 0 with a**x == b (mod m), by trying x = 0, 1, ...
    The powers a**x mod m are each fixed by the one before, so once one
    repeats they cycle; m + 1 powers must repeat, so every value that ever
    occurs occurs for some x < m."""
    v = 1 % m
    for x in range(m):
        if v == b % m:
            return x
        v = v * a % m
    return None


class TestOrder(unittest.TestCase):
    def test_against_naive(self):
        # every m <= 300 and 0 <= a < m: None exactly when gcd(a, m) > 1
        for m in range(1, 301):
            for a in range(m):
                got = order(a, m)
                self.assertEqual(got, order_naive(a, m), (a, m))
                self.assertEqual(got is None, math.gcd(a, m) != 1)
                if got is not None:
                    self.assertEqual(phi(m) % got, 0)

    def test_large(self):
        rng = random.Random(SEED)
        for _ in range(300):
            m = rng.randint(2, 10 ** 12)
            a = rng.randint(1, m - 1)
            k = order(a, m)
            if math.gcd(a, m) != 1:
                self.assertIsNone(k)
                continue
            # a**k == 1, and no k / q for a prime q of k gives 1: so k is the order
            self.assertEqual(pow(a, k, m), 1)
            q = 2
            rest = k
            while q * q <= rest:
                if rest % q == 0:
                    self.assertNotEqual(pow(a, k // q, m), 1)
                    while rest % q == 0:
                        rest //= q
                q += 1
            if rest > 1:
                self.assertNotEqual(pow(a, k // rest, m), 1)


class TestPrimitiveRoot(unittest.TestCase):
    def test_against_orders(self):
        # every m <= 500: the smallest g whose order is phi(m), or None
        for m in range(1, 501):
            ph = phi(m)
            gens = [g for g in range(1, max(m, 2)) if order(g, m) == ph]
            self.assertEqual(primitive_root(m), gens[0] if gens else None, m)
            self.assertEqual(has_primitive_root(m), bool(gens), m)
            for g in range(1, max(m, 2)):
                self.assertEqual(is_primitive_root(g, m), order(g, m) == ph, (g, m))

    def test_count_mod_primes(self):
        # mod a prime p there are phi(p - 1) primitive roots
        for p in primes_up_to(400):
            self.assertEqual(sum(1 for g in range(1, p) if is_primitive_root(g, p)), phi(p - 1))

    def test_powers_cover(self):
        # the powers of a primitive root are every unit
        for p in primes_up_to(300):
            g = primitive_root(p)
            self.assertEqual(sorted(pow(g, k, p) for k in range(p - 1)), list(range(1, p)))

    def test_large_primes(self):
        self.assertEqual(primitive_root(10 ** 9 + 7), 5)
        self.assertEqual(primitive_root(998244353), 3)


class TestDiscreteLog(unittest.TestCase):
    def test_against_search(self):
        # every m <= 60 and every 0 <= a, b < m, coprime or not
        for m in range(1, 61):
            for a in range(m):
                for b in range(m):
                    self.assertEqual(discrete_log(a, b, m), search_log(a, b, m), (a, b, m))

    def test_coprime_against_search(self):
        for m in range(1, 61):
            for a in range(m):
                if math.gcd(a, m) == 1:
                    for b in range(m):
                        self.assertEqual(discrete_log_coprime(a, b, m), search_log(a, b, m))

    def test_negative_and_large_arguments(self):
        for a, b, m in ((-3, 5, 7), (10, -1, 11), (12, 100, 13)):
            self.assertEqual(discrete_log(a, b, m), search_log(a % m, b % m, m))

    def test_random_medium(self):
        # m up to 10**4, any a: against the search
        rng = random.Random(SEED)
        for _ in range(300):
            m = rng.randint(1, 10 ** 4)
            a = rng.randrange(m)
            b = pow(a, rng.randint(0, 3 * m), m) if rng.random() < 0.7 else rng.randrange(m)
            self.assertEqual(discrete_log(a, b, m), search_log(a, b, m), (a, b, m))

    def test_random_large_coprime(self):
        # m up to 10**9, a coprime: the answer solves it and is below the order
        # of a, which makes it the smallest (a**0, ..., a**(ord-1) are distinct)
        rng = random.Random(SEED)
        for _ in range(60):
            m = rng.randint(2, 10 ** 9)
            a = rng.randrange(1, m)
            if math.gcd(a, m) != 1:
                continue
            b = pow(a, rng.randint(0, 10 ** 12), m)
            x = discrete_log_coprime(a, b, m)
            self.assertEqual(pow(a, x, m), b)
            self.assertLess(x, order(a, m))

    def test_primitive_root_logs(self):
        # mod a prime with primitive root g, every x < p - 1 comes back
        rng = random.Random(SEED)
        for p in (10 ** 9 + 7, 998244353, 1000003):
            g = primitive_root(p)
            for _ in range(10):
                x = rng.randrange(p - 1)
                self.assertEqual(discrete_log(g, pow(g, x, p), p), x)


class TestTrace(unittest.TestCase):
    def test_trace(self):
        self.assertEqual(bsgs_trace(5, 6, 23)["result"], 18)
        for m in range(2, 40):
            for a in range(1, m):
                if math.gcd(a, m) == 1:
                    for b in range(m):
                        self.assertEqual(bsgs_trace(a, b, m)["result"], search_log(a, b, m))


if __name__ == "__main__":
    unittest.main()
