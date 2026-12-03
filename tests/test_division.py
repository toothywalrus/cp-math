"""Lesson 2: every function against brute force, on many inputs."""
import math
import random
import unittest
from fractions import Fraction

from cpmath.division import (ceil_div, ceil_sqrt, count_congruent,
                             count_multiples, is_square, isqrt, isqrt_steps,
                             trunc_div, trunc_mod)
from cpmath.multiples_trace import multiples_trace

SEED = 20261203
SMALL = range(-30, 31)
NONZERO = [b for b in SMALL if b != 0]


def brute_floor(a, b):
    """The q with q <= a/b < q + 1, found by searching."""
    x = Fraction(a, b)
    q = -abs(a) - 1
    while q + 1 <= x:
        q += 1
    return q


def big_ints(n, bits=200):
    rng = random.Random(SEED)
    return [rng.getrandbits(rng.randint(1, bits)) * rng.choice((1, -1)) for _ in range(n)]


class TestPythonDivision(unittest.TestCase):
    def test_floor_division_and_remainder(self):
        # The language facts the lesson relies on, for every sign.
        for a in SMALL:
            for b in NONZERO:
                q, r = a // b, a % b
                self.assertEqual(q, brute_floor(a, b), (a, b))
                self.assertEqual(q * b + r, a)
                if b > 0:
                    self.assertTrue(0 <= r < b)
                else:
                    self.assertTrue(b < r <= 0)
                self.assertEqual(divmod(a, b), (q, r))

    def test_nested_floor(self):
        for n in range(-200, 201):
            for a in range(1, 15):
                for b in range(1, 15):
                    self.assertEqual(n // a // b, n // (a * b), (n, a, b))
                    # and with C++'s truncation
                    self.assertEqual(trunc_div(trunc_div(n, a), b), trunc_div(n, a * b))


class TestCeilDiv(unittest.TestCase):
    def test_small(self):
        for a in SMALL:
            for b in NONZERO:
                self.assertEqual(ceil_div(a, b), math.ceil(Fraction(a, b)), (a, b))

    def test_plus_b_minus_one(self):
        # (a + b - 1) // b is the ceiling for b > 0 and every a (floor division).
        for a in SMALL:
            for b in range(1, 31):
                self.assertEqual((a + b - 1) // b, ceil_div(a, b))

    def test_large(self):
        xs = big_ints(3000)
        for a, b in zip(xs, xs[1:]):
            if b:
                self.assertEqual(ceil_div(a, b), math.ceil(Fraction(a, b)))


class TestTruncation(unittest.TestCase):
    def test_small(self):
        for a in SMALL:
            for b in NONZERO:
                q = trunc_div(a, b)
                self.assertEqual(q, math.trunc(Fraction(a, b)), (a, b))
                r = trunc_mod(a, b)
                self.assertEqual(q * b + r, a)
                self.assertTrue(abs(r) < abs(b))
                self.assertTrue(r == 0 or (r < 0) == (a < 0), (a, b, r))
                self.assertEqual(r, int(math.fmod(a, b)))

    def test_large(self):
        xs = big_ints(3000)
        for a, b in zip(xs, xs[1:]):
            if b:
                self.assertEqual(trunc_div(a, b), math.trunc(Fraction(a, b)))

    def test_floor_from_trunc(self):
        # The C++ correction: floor = trunc - 1 when inexact and signs differ.
        for a in SMALL:
            for b in NONZERO:
                q = trunc_div(a, b)
                if trunc_mod(a, b) != 0 and (a < 0) != (b < 0):
                    q -= 1
                self.assertEqual(q, a // b)


class TestFloatQuotient(unittest.TestCase):
    def test_int_of_true_division_truncates_below_2_53(self):
        # The lesson's claim: for |a| < 2**53 and b != 0, int(a / b) is the
        # truncated quotient (a non-integer a/b is at least 1/|b| from an
        # integer, more than half a float spacing).
        rng = random.Random(SEED)
        for _ in range(20000):
            a = rng.randint(-2 ** 53 + 1, 2 ** 53 - 1)
            b = rng.choice((rng.randint(1, 2 ** 53 - 1), rng.randint(1, 1000)))
            b *= rng.choice((1, -1))
            self.assertEqual(int(a / b), trunc_div(a, b), (a, b))
        for b in range(1, 2000):
            for a in (2 ** 53 - 1, 2 ** 53 - 2, -(2 ** 53 - 1)):
                self.assertEqual(int(a / b), trunc_div(a, b), (a, b))

    def test_and_above_it_fails(self):
        self.assertNotEqual(int((10 ** 18 - 1) / 1), 10 ** 18 - 1)
        self.assertNotEqual(math.ceil((10 ** 18 + 1) / 2), ceil_div(10 ** 18 + 1, 2))


class TestCounting(unittest.TestCase):
    def test_count_multiples(self):
        for lo in range(-25, 26):
            for hi in range(lo - 3, 26):
                for k in range(1, 12):
                    brute = sum(1 for x in range(lo, hi + 1) if x % k == 0)
                    self.assertEqual(count_multiples(lo, hi, k), brute, (lo, hi, k))

    def test_count_multiples_truncating_is_wrong_for_negatives(self):
        # The C++ version of the formula, with truncation, miscounts.
        wrong = [(lo, hi, k) for lo in range(-20, 1) for hi in range(lo, 21) for k in range(2, 8)
                 if trunc_div(hi, k) - trunc_div(lo - 1, k) != count_multiples(lo, hi, k)]
        self.assertTrue(wrong)
        self.assertIn((-9, 13, 4), wrong)
        # ...and is right when lo >= 1.
        for lo in range(1, 30):
            for hi in range(lo, 40):
                for k in range(1, 8):
                    self.assertEqual(trunc_div(hi, k) - trunc_div(lo - 1, k),
                                     count_multiples(lo, hi, k))

    def test_count_congruent(self):
        for lo in range(-15, 16):
            for hi in range(lo, 16):
                for k in range(1, 8):
                    for r in range(-8, 9):
                        brute = sum(1 for x in range(lo, hi + 1) if x % k == r % k)
                        self.assertEqual(count_congruent(lo, hi, r, k), brute)

    def test_large_ranges(self):
        rng = random.Random(SEED)
        for _ in range(2000):
            lo = rng.randint(-10 ** 18, 10 ** 18)
            hi = lo + rng.randint(0, 3000)
            k = rng.randint(1, 50)
            brute = sum(1 for x in range(lo, hi + 1) if x % k == 0)
            self.assertEqual(count_multiples(lo, hi, k), brute)


class TestIsqrt(unittest.TestCase):
    def test_small(self):
        for n in range(0, 20000):
            r = isqrt(n)
            self.assertTrue(r * r <= n < (r + 1) * (r + 1), n)
            c = ceil_sqrt(n)
            self.assertTrue(c * c >= n and (c == 0 or (c - 1) * (c - 1) < n), n)
            self.assertEqual(is_square(n), r * r == n)

    def test_around_squares_and_large(self):
        rng = random.Random(SEED)
        cases = []
        for _ in range(1000):
            k = rng.getrandbits(rng.randint(1, 200))
            cases += [k * k - 1, k * k, k * k + 1]
        cases += [2 ** 63 - 1, 2 ** 64 - 1, 10 ** 18, 67108865 ** 2 - 1]
        for n in cases:
            if n >= 0:
                self.assertEqual(isqrt(n), math.isqrt(n), n)
                s = isqrt(n)
                self.assertEqual(ceil_sqrt(n), s if s * s == n else s + 1)

    def test_negative(self):
        with self.assertRaises(ValueError):
            isqrt(-1)
        self.assertFalse(is_square(-4))

    def test_newton_steps(self):
        # The proof's two claims: no value below isqrt(n), strictly decreasing.
        for n in list(range(1, 3000)) + [10 ** 18, 2 ** 100 + 7]:
            xs = isqrt_steps(n)
            s = math.isqrt(n)
            self.assertEqual(xs[-1], s)
            self.assertTrue(all(x >= s for x in xs))
            self.assertTrue(all(x > y for x, y in zip(xs, xs[1:])))

    def test_float_sqrt_goes_wrong(self):
        n = 67108865 ** 2 - 1
        self.assertEqual(int(math.sqrt(n)), 67108865)
        self.assertEqual(math.isqrt(n), 67108864)
        # and k*k - 1 is still right just below that k
        for k in range(67108865 - 2000, 67108865):
            self.assertEqual(int(math.sqrt(k * k - 1)), k - 1)


class TestTrace(unittest.TestCase):
    def test_trace_counts(self):
        t = multiples_trace(-9, 13, 4)
        self.assertEqual(t["count"], 6)
        self.assertEqual(t["count_trunc"], 5)
        for f in t["frames"]:
            self.assertTrue(f["caption"])


if __name__ == "__main__":
    unittest.main()
