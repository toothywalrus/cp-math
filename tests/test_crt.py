"""Lesson 16: the Chinese remainder theorem against a search, for coprime
and non-coprime moduli."""
import math
import random
import unittest

from cpmath.crt import crt, crt_consistent, crt_coprime, crt_pair
from cpmath.crt_trace import crt_trace

SEED = 20261216


def lcm_all(ms):
    out = 1
    for m in ms:
        out = out * m // math.gcd(out, m)
    return out


def search(residues, moduli):
    """Every x in [0, lcm) satisfying all the congruences; only the x that
    satisfy the first one are tried."""
    L = lcm_all(moduli)
    start, step = (residues[0] % moduli[0], moduli[0]) if moduli else (0, 1)
    return [x for x in range(start, L, step) if all((x - a) % m == 0 for a, m in zip(residues, moduli))], L


class TestPair(unittest.TestCase):
    def test_against_search(self):
        # every m1, m2 <= 24 and a1, a2 in -30..30: one solution mod lcm, or none
        for m1 in range(1, 25):
            for m2 in range(1, 25):
                for a1 in range(-30, 31, 3):
                    for a2 in range(-30, 31):
                        found, L = search([a1, a2], [m1, m2])
                        got = crt_pair(a1, m1, a2, m2)
                        if found:
                            self.assertEqual(len(found), 1)
                            self.assertEqual(got, (found[0], L), (a1, m1, a2, m2))
                        else:
                            self.assertIsNone(got, (a1, m1, a2, m2))
                        self.assertEqual(got is not None, (a1 - a2) % math.gcd(m1, m2) == 0)

    def test_remainder_map(self):
        # for coprime m, n: k -> (k % m, k % n) and back is the identity on [0, mn)
        for m in range(1, 31):
            for n in range(1, 31):
                if math.gcd(m, n) == 1:
                    for k in range(m * n):
                        self.assertEqual(crt_pair(k % m, m, k % n, n), (k, m * n))


class TestSystems(unittest.TestCase):
    def test_random_small(self):
        rng = random.Random(SEED)
        for _ in range(4000):
            k = rng.randint(0, 5)
            moduli = [rng.randint(1, 30) for _ in range(k)]
            residues = [rng.randint(-50, 50) for _ in range(k)]
            got = crt(residues, moduli)
            self.assertEqual(got is not None, crt_consistent(residues, moduli))
            found, L = search(residues, moduli) if lcm_all(moduli) <= 10 ** 5 else (None, lcm_all(moduli))
            if got is not None:
                a, m = got
                self.assertEqual(m, L)
                self.assertTrue(0 <= a < m)
                self.assertTrue(all((a - r) % q == 0 for r, q in zip(residues, moduli)))
            if found is not None:
                self.assertEqual(got, (found[0], L) if found else None)

    def test_coprime_formula(self):
        rng = random.Random(SEED)
        for _ in range(2000):
            moduli = []
            while len(moduli) < rng.randint(1, 6):
                m = rng.randint(1, 10 ** rng.randint(1, 18))
                if all(math.gcd(m, q) == 1 for q in moduli):
                    moduli.append(m)
            residues = [rng.randint(-10 ** 20, 10 ** 20) for _ in moduli]
            self.assertEqual(crt_coprime(residues, moduli), crt(residues, moduli))

    def test_large(self):
        rng = random.Random(SEED)
        for _ in range(2000):
            g = rng.randint(1, 10 ** 6)
            m1, m2 = g * rng.randint(1, 10 ** 12), g * rng.randint(1, 10 ** 12)
            x = rng.randint(0, 10 ** 40)
            a, m = crt_pair(x % m1, m1, x % m2, m2)
            self.assertEqual(m, m1 * m2 // math.gcd(m1, m2))
            self.assertEqual(a, x % m)

    def test_empty(self):
        self.assertEqual(crt([], []), (0, 1))


class TestTrace(unittest.TestCase):
    def test_trace(self):
        t = crt_trace([2, 3, 2, 5], [3, 5, 7, 6])
        self.assertEqual(t["result"], [23, 210])
        self.assertEqual(crt([2, 3, 2, 5], [3, 5, 7, 6]), (23, 210))


if __name__ == "__main__":
    unittest.main()
