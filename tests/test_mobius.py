"""Lesson 22: the Moebius function against its definition, and everything
counted with it against a gcd count or an enumeration."""
import math
import random
import unittest
from itertools import product

from cpmath.linear_sieve import mobius_sieve
from cpmath.mobius import (coprime_pairs, coprime_pairs_in, invert_divisor_sums, invert_multiple_sums,
                           mobius, pairs_by_gcd, pairs_divisible, pairs_with_gcd, primitive_words,
                           sum_over_divisors)
from cpmath.mobius_trace import mobius_trace
from cpmath.totient import phi
from cpmath.trial_division import divisors


class TestMobius(unittest.TestCase):
    def test_two_ways(self):
        self.assertEqual([mobius(n) for n in range(1, 3001)], mobius_sieve(3000)[1:])

    def test_sum_over_divisors(self):
        for n in range(1, 2001):
            self.assertEqual(sum(mobius(d) for d in divisors(n)), 1 if n == 1 else 0)

    def test_multiplicative(self):
        for a in range(1, 60):
            for b in range(1, 60):
                if math.gcd(a, b) == 1:
                    self.assertEqual(mobius(a * b), mobius(a) * mobius(b))

    def test_coprime_pairs(self):
        # every grid up to 40 x 40, and every gcd in it
        for N in range(41):
            for M in range(N + 1):
                count = {}
                for a in range(1, N + 1):
                    for b in range(1, M + 1):
                        g = math.gcd(a, b)
                        count[g] = count.get(g, 0) + 1
                self.assertEqual(coprime_pairs(N, M), count.get(1, 0))
                self.assertEqual(coprime_pairs(M, N), count.get(1, 0))
                if N % 8 == 0:
                    for g in range(1, N + 2):
                        self.assertEqual(pairs_with_gcd(N, M, g), count.get(g, 0))

    def test_coprime_pairs_through_phi(self):
        for N in (1, 10, 500, 3000):
            self.assertEqual(coprime_pairs(N, N), 2 * sum(phi(n) for n in range(1, N + 1)) - 1)

    def test_inversion(self):
        rng = random.Random(22)
        for size in list(range(30)) + [500]:
            f = [0] + [rng.randint(-99, 99) for _ in range(size)]
            g = sum_over_divisors(f)
            self.assertEqual(g[1:], [sum(f[d] for d in divisors(n)) for n in range(1, size + 1)])
            self.assertEqual(invert_divisor_sums(g), f)
            self.assertEqual([sum(mobius(n // d) * g[d] for d in divisors(n)) for n in range(1, size + 1)], f[1:])
            G = [0] + [sum(f[m] for m in range(d, size + 1, d)) for d in range(1, size + 1)]
            self.assertEqual(invert_multiple_sums(G), f)
            self.assertEqual([sum(mobius(m // d) * G[m] for m in range(d, size + 1, d))
                              for d in range(1, size + 1)], f[1:])

    def test_arrays(self):
        rng = random.Random(23)
        for _ in range(300):
            values = [rng.randint(1, 60) for _ in range(rng.randrange(25))]
            gcds = [math.gcd(values[i], values[j]) for j in range(len(values)) for i in range(j)]
            self.assertEqual(coprime_pairs_in(values), gcds.count(1))
            F = pairs_by_gcd(values)
            self.assertEqual(F[1:], [gcds.count(g) for g in range(1, len(F))])
            self.assertEqual(sum(g * c for g, c in enumerate(F)), sum(gcds))
            self.assertEqual(pairs_divisible(values)[1:],
                             [sum(g % d == 0 for g in gcds) for d in range(1, len(F))])

    def test_primitive_words(self):
        for k in range(1, 4):
            for n in range(1, 9):
                count = sum(1 for w in product(range(k), repeat=n)
                            if not any(n % d == 0 and w == w[:d] * (n // d) for d in range(1, n)))
                self.assertEqual(primitive_words(k, n), count, (k, n))

    def test_trace(self):
        t = mobius_trace(20)
        self.assertEqual(len(t["frames"]), 1 + 10 + 1)
        self.assertEqual(t["f"], [phi(n) for n in range(1, 21)])


if __name__ == "__main__":
    unittest.main()
