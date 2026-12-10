"""Lesson 13: modular inverses against a search, Python's pow and exact
fractions."""
import math
import random
import unittest
from fractions import Fraction

from cpmath.inverse import batch_inverses, div_mod, inverse, inverse_fermat, inverses_upto
from cpmath.inverse_trace import euclid_trace, table_trace
from cpmath.sieve import primes_up_to

SEED = 20261210
MOD = 10 ** 9 + 7


class TestInverse(unittest.TestCase):
    def test_against_search(self):
        # every a in -60..60 and m in 1..60: an inverse exists exactly when
        # gcd(a, m) == 1, and it is the only x in [0, m) with a*x == 1 (mod m)
        for m in range(1, 61):
            for a in range(-60, 61):
                found = [x for x in range(m) if (a * x - 1) % m == 0]
                if math.gcd(a, m) == 1:
                    self.assertEqual(found, [inverse(a, m)], (a, m))
                else:
                    self.assertEqual(found, [], (a, m))
                    with self.assertRaises(ValueError):
                        inverse(a, m)

    def test_against_builtin(self):
        rng = random.Random(SEED)
        for _ in range(5000):
            m = rng.randint(1, 2 ** rng.randint(1, 128))
            a = rng.randint(-2 ** 130, 2 ** 130)
            if math.gcd(a, m) == 1:
                self.assertEqual(inverse(a, m), pow(a, -1, m), (a, m))
            else:
                with self.assertRaises(ValueError):
                    pow(a, -1, m)
                with self.assertRaises(ValueError):
                    inverse(a, m)

    def test_fermat(self):
        # a**(p-1) == 1 for every prime p < 500 and every a not divisible by p
        for p in primes_up_to(500):
            for a in range(1, p):
                self.assertEqual(pow(a, p - 1, p), 1, (a, p))
                self.assertEqual(inverse_fermat(a, p), inverse(a, p), (a, p))
            with self.assertRaises(ValueError):
                inverse_fermat(0, p)
        rng = random.Random(SEED)
        for _ in range(2000):
            a = rng.randint(1, MOD - 1)
            self.assertEqual(inverse_fermat(a, MOD), inverse(a, MOD))

    def test_fermat_fails_for_composites(self):
        # for each composite m < 200 some a coprime to m has a**(m-2) not its inverse
        primes = set(primes_up_to(200))
        for m in range(4, 200):
            if m in primes:
                continue
            self.assertTrue(any(a * pow(a, m - 2, m) % m != 1
                                for a in range(1, m) if math.gcd(a, m) == 1), m)

    def test_division(self):
        rng = random.Random(SEED)
        for _ in range(2000):
            m = rng.randint(2, 10 ** 6)
            a, b = rng.randint(-10 ** 9, 10 ** 9), rng.randint(-10 ** 9, 10 ** 9)
            if math.gcd(a, m) == 1:
                x = div_mod(b, a, m)
                self.assertTrue(0 <= x < m)
                self.assertEqual(a * x % m, b % m)
        # a fraction reduced mod p is the sum of the reduced fractions
        h = sum(Fraction(1, i) for i in range(1, 201))
        self.assertEqual(div_mod(h.numerator, h.denominator, MOD),
                         sum(inverse(i, MOD) for i in range(1, 201)) % MOD)


class TestTables(unittest.TestCase):
    def test_inverses_upto(self):
        for p in primes_up_to(300):
            for n in (0, 1, p // 2, p - 1):
                inv = inverses_upto(n, p)
                self.assertEqual(len(inv), n + 1)
                for i in range(1, n + 1):
                    self.assertEqual(inv[i], pow(i, -1, p), (i, p))
            with self.assertRaises(ValueError):
                inverses_upto(p, p)
        # mod 15 the recurrence breaks: 4 has an inverse, the remainder 3 does not
        self.assertEqual(inverse(4, 15), 4)
        self.assertEqual(divmod(15, 4), (3, 3))
        with self.assertRaises(ValueError):
            inverse(3, 15)
        inv = inverses_upto(10 ** 5, MOD)
        self.assertTrue(all(i * inv[i] % MOD == 1 for i in range(1, 10 ** 5 + 1)))

    def test_batch(self):
        rng = random.Random(SEED)
        for _ in range(500):
            m = rng.randint(1, 10 ** 12)
            xs = [x for x in (rng.randint(-10 ** 12, 10 ** 12) for _ in range(rng.randint(0, 20)))
                  if math.gcd(x, m) == 1]
            self.assertEqual(batch_inverses(xs, m), [pow(x, -1, m) for x in xs])
        with self.assertRaises(ValueError):
            batch_inverses([3, 4, 5], 6)


class TestTraces(unittest.TestCase):
    def test_euclid(self):
        for m in range(2, 80):
            for a in range(1, m):
                t = euclid_trace(a, m)
                self.assertEqual(t["gcd"], math.gcd(a, m))
                self.assertEqual(t["inverse"], pow(a, -1, m) if t["gcd"] == 1 else None)
                for f in t["frames"]:
                    for row in f["blocks"][0]["table"]["rows"]:
                        q, r, x, check = row["v"]
                        self.assertEqual(r % m, a * x % m)

    def test_table(self):
        t = table_trace(12, 13)
        self.assertEqual(t["inverses"], [pow(i, -1, 13) for i in range(1, 13)])
        self.assertEqual(len(t["frames"]), 13)


if __name__ == "__main__":
    unittest.main()
