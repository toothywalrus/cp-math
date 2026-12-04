"""Lesson 6: the answers to "Try it yourself", each checked by brute force
or by running the sieve's loop."""
import math
import unittest

from cpmath.linear_sieve import linear_sieve_counts


def spf(m):
    return next(d for d in range(2, m + 1) if m % d == 0)


def phi(m):
    return sum(1 for k in range(1, m + 1) if math.gcd(k, m) == 1)


def mu(m):
    if any(m % (k * k) == 0 for k in range(2, math.isqrt(m) + 1)):
        return 0
    return (-1) ** sum(1 for p in range(2, m + 1) if m % p == 0 and spf(p) == p)


def d(m):
    return sum(1 for k in range(1, m + 1) if m % k == 0)


class TestExercises(unittest.TestCase):
    def test_1_who_writes(self):
        # composite m is written by i = m // spf(m) with p = spf(m)
        self.assertEqual((36 // spf(36), spf(36)), (18, 2))
        self.assertEqual((45 // spf(45), spf(45)), (15, 3))
        writers = {}
        for m in range(4, 51):
            if spf(m) != m:
                writers.setdefault(m // spf(m), []).append(m)
        best = max(writers, key=lambda i: len(writers[i]))
        self.assertEqual((best, writers[best]), (7, [14, 21, 35, 49]))
        self.assertEqual(sorted(len(v) for v in writers.values())[-2], 3)

    def test_2_looks(self):
        writes, tests, _ = linear_sieve_counts(100)
        self.assertEqual((writes, tests), (74, 169))
        # every i stops on a look that does not write, except the primes
        # i with i * i <= 100, which run out of primes instead
        self.assertEqual(tests - writes, 99 - 4)

    def test_3_rules(self):
        self.assertEqual((phi(45), mu(45), d(45)), (24, 0, 6))
        self.assertEqual((phi(90), mu(90), d(90)), (24, 0, 12))
        self.assertEqual((phi(135), mu(135), d(135)), (72, 0, 8))

    def test_4_omega_rule(self):
        def omega(m):
            return sum(1 for p in range(2, m + 1) if m % p == 0 and spf(p) == p)
        for i in range(2, 300):
            for p in (2, 3, 5, 7, 11, 13):
                if p <= spf(i):
                    self.assertEqual(omega(i * p), omega(i) + (p != spf(i)))

    def test_5_perfect(self):
        self.assertEqual([m for m in range(1, 10 ** 4 + 1)
                          if sum(k for k in range(1, m // 2 + 1) if m % k == 0) == m],
                         [6, 28, 496, 8128])


if __name__ == "__main__":
    unittest.main()
