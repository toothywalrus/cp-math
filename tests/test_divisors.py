"""Lesson 9: the divisor functions against brute force and against
lessons 4 and 6."""
import math
import random
import unittest

from cpmath.divisor_sieve_trace import divisor_sieve_trace
from cpmath.divisors import (divisor_count_sieve, divisor_lists, divisor_sum_sieve,
                             divisors_from_factors, harmonic_steps, max_divisors,
                             num_divisors, sum_divisors)
from cpmath.linear_sieve import divisor_counts, divisor_sums
from cpmath.trial_division import divisors, factorize

SEED = 20261204


def brute_divisors(n):
    return [k for k in range(1, n + 1) if n % k == 0]


class TestFromFactors(unittest.TestCase):
    def test_every_small_n(self):
        for n in range(1, 3001):
            want = brute_divisors(n)
            f = factorize(n)
            self.assertEqual(num_divisors(f), len(want), n)
            self.assertEqual(sum_divisors(f), sum(want), n)
            self.assertEqual(divisors_from_factors(f), want, n)

    def test_random_large_against_lesson_4(self):
        # lesson 4's divisors() pairs d with n // d up to sqrt(n)
        rng = random.Random(SEED)
        for _ in range(300):
            n = rng.randint(1, 10 ** 10)
            want = divisors(n)
            f = factorize(n)
            self.assertEqual(divisors_from_factors(f), want, n)
            self.assertEqual(num_divisors(f), len(want), n)
            self.assertEqual(sum_divisors(f), sum(want), n)
        x = 735134400
        self.assertEqual(divisors_from_factors(factorize(x)), divisors(x))
        self.assertEqual(sum_divisors(factorize(x)), 3809756160)


class TestSieves(unittest.TestCase):
    def test_small_against_brute_force(self):
        d, s, lists = divisor_count_sieve(2000), divisor_sum_sieve(2000), divisor_lists(2000)
        self.assertEqual((d[0], s[0], lists[0]), (0, 0, []))
        for m in range(1, 2001):
            want = brute_divisors(m)
            self.assertEqual(lists[m], want, m)
            self.assertEqual(d[m], len(want), m)
            self.assertEqual(s[m], sum(want), m)

    def test_against_lesson_6(self):
        n = 10 ** 6
        self.assertEqual(divisor_count_sieve(n), divisor_counts(n))
        self.assertEqual(divisor_sum_sieve(n), divisor_sums(n))

    def test_harmonic_steps(self):
        # n//1 + ... + n//n = d(1) + ... + d(n), and the loop's own count
        for n in range(0, 500):
            self.assertEqual(harmonic_steps(n), sum(divisor_count_sieve(n)), n)
            self.assertEqual(harmonic_steps(n), sum(len(range(i, n + 1, i)) for i in range(1, n + 1)), n)
        self.assertEqual(harmonic_steps(10 ** 6), sum(divisor_counts(10 ** 6)))


class TestMaxDivisors(unittest.TestCase):
    def test_against_the_sieve(self):
        d = divisor_count_sieve(10 ** 6)
        best, arg, k = 0, 0, 0
        checkpoints = {10, 100, 999, 1000, 5040, 10 ** 4, 55440, 10 ** 5, 720719, 720720, 10 ** 6}
        for n in range(1, 10 ** 6 + 1):
            if d[n] > best:
                best, arg = d[n], n
            if n in checkpoints:
                self.assertEqual(max_divisors(n), (best, arg), n)
        rng = random.Random(SEED)
        for _ in range(200):
            n = rng.randint(1, 10 ** 4)
            self.assertEqual(max_divisors(n), (max(d[1:n + 1]), d.index(max(d[1:n + 1]))), n)

    def test_large_values(self):
        # each n found really has that many divisors, and is <= the limit
        for k in (9, 12, 18):
            most, n = max_divisors(10 ** k)
            self.assertLessEqual(n, 10 ** k)
            self.assertEqual(num_divisors(factorize(n)) if k < 13 else
                             math.prod(e + 1 for _, e in self.factor_small(n)), most)
        self.assertEqual(max_divisors(10 ** 9), (1344, 735134400))
        self.assertEqual(max_divisors(10 ** 18), (103680, 897612484786617600))

    @staticmethod
    def factor_small(n):
        """Factor n whose prime factors are all below 100."""
        f = []
        for p in range(2, 100):
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            if e:
                f.append((p, e))
        assert n == 1
        return f


class TestTrace(unittest.TestCase):
    def test_trace(self):
        t = divisor_sieve_trace(30)
        self.assertEqual(t["steps"], 111)
        labels = t["frames"][-1]["labels"]
        for m in range(1, 31):
            self.assertEqual(labels[str(m)], str(len(brute_divisors(m))))


if __name__ == "__main__":
    unittest.main()
