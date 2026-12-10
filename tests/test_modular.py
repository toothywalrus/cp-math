"""Lesson 11: arithmetic mod m, against exact big-integer arithmetic and
brute-force counts."""
import math
import random
import unittest

from cpmath.division import trunc_mod
from cpmath.modular import (MOD, congruent, count_pairs_divisible, count_subarrays_divisible,
                            decimal_mod, factorial_mod, poly_mod, prod_mod)
from cpmath.residues_trace import residues_trace

SEED = 20261210


class TestCongruence(unittest.TestCase):
    def test_against_definition(self):
        # m | a - b, checked by searching for the multiple
        for m in range(1, 13):
            for a in range(-30, 31):
                for b in range(-30, 31):
                    want = any(a - b == m * q for q in range(-60, 61))
                    self.assertEqual(congruent(a, b, m), want, (a, b, m))
                    self.assertEqual(congruent(a, b, m), a % m == b % m, (a, b, m))

    def test_python_remainder_is_the_residue(self):
        # for m > 0, a % m is in [0, m) and congruent to a, for every sign of a
        for m in range(1, 20):
            for a in range(-200, 201):
                self.assertTrue(0 <= a % m < m)
                self.assertTrue(congruent(a, a % m, m))
                r = trunc_mod(a, m)             # C++'s remainder
                self.assertEqual(r + m if r < 0 else r, a % m, (a, m))

    def test_operations_survive_reduction(self):
        rng = random.Random(SEED)
        for _ in range(3000):
            m = rng.randint(1, 10 ** 12)
            a, b = rng.randint(-10 ** 30, 10 ** 30), rng.randint(-10 ** 30, 10 ** 30)
            ra, rb = a % m, b % m
            self.assertEqual((a + b) % m, (ra + rb) % m)
            self.assertEqual((a - b) % m, (ra - rb) % m)
            self.assertEqual((a * b) % m, (ra * rb) % m)
            e = rng.randint(0, 40)
            self.assertEqual(a ** e % m, ra ** e % m)

    def test_divisor_of_modulus(self):
        # a congruence mod M holds mod every divisor d of M
        rng = random.Random(SEED)
        for _ in range(2000):
            mm = rng.randint(1, 10 ** 6)
            x = rng.randint(-10 ** 20, 10 ** 20)
            y = x + mm * rng.randint(-10 ** 6, 10 ** 6)
            for d in range(1, 50):
                if mm % d == 0:
                    self.assertTrue(congruent(x, y, d))
                    self.assertEqual(x % mm % d, x % d)


class TestCancellation(unittest.TestCase):
    def test_cancel_divides_the_modulus(self):
        # a*c == b*c (mod m) exactly when a == b (mod m / gcd(c, m))
        for m in range(1, 25):
            for c in range(-12, 13):
                mm = m // math.gcd(c, m)
                for a in range(-15, 16):
                    for b in range(-15, 16):
                        self.assertEqual(congruent(a * c, b * c, m), congruent(a, b, mm),
                                         (a, b, c, m))

    def test_digit_sum_mod_9(self):
        rng = random.Random(SEED)
        for _ in range(2000):
            s = str(rng.randint(0, 10 ** 60))
            self.assertEqual(decimal_mod(s, 9), sum(map(int, s)) % 9)
            self.assertTrue(congruent(int(s), sum(map(int, s)), 9))


class TestReduced(unittest.TestCase):
    def test_prod_and_factorial(self):
        rng = random.Random(SEED)
        for n in range(0, 300):
            for m in (1, 2, 12, 97, MOD, 2 ** 64):
                self.assertEqual(factorial_mod(n, m), math.factorial(n) % m, (n, m))
        for _ in range(500):
            xs = [rng.randint(-10 ** 12, 10 ** 12) for _ in range(rng.randint(0, 30))]
            m = rng.randint(1, 10 ** 9)
            self.assertEqual(prod_mod(xs, m), math.prod(xs) % m)
        self.assertEqual(factorial_mod(10 ** 5, MOD), math.factorial(10 ** 5) % MOD)

    def test_poly(self):
        rng = random.Random(SEED)
        for _ in range(2000):
            c = [rng.randint(-10 ** 9, 10 ** 9) for _ in range(rng.randint(0, 8))]
            x, m = rng.randint(-10 ** 18, 10 ** 18), rng.randint(1, 10 ** 12)
            d = len(c) - 1
            want = sum(ci * x ** (d - i) for i, ci in enumerate(c)) % m
            self.assertEqual(poly_mod(c, x, m), want)

    def test_decimal(self):
        rng = random.Random(SEED)
        for _ in range(2000):
            s = str(rng.randint(0, 10 ** rng.randint(1, 1000)))
            m = rng.randint(1, 10 ** 12)
            self.assertEqual(decimal_mod(s, m), int(s) % m)
        self.assertEqual(decimal_mod("000123", 7), 123 % 7)


class TestCounting(unittest.TestCase):
    def test_against_brute_force(self):
        rng = random.Random(SEED)
        for _ in range(3000):
            nums = [rng.randint(-20, 20) for _ in range(rng.randint(0, 25))]
            k = rng.randint(1, 9)
            sub = sum(sum(nums[l:r]) % k == 0
                      for l in range(len(nums)) for r in range(l + 1, len(nums) + 1))
            pairs = sum((nums[i] + nums[j]) % k == 0
                        for i in range(len(nums)) for j in range(i + 1, len(nums)))
            self.assertEqual(count_subarrays_divisible(nums, k), sub, (nums, k))
            self.assertEqual(count_pairs_divisible(nums, k), pairs, (nums, k))


class TestTrace(unittest.TestCase):
    def test_figure(self):
        t = residues_trace(-15, 19, 5)
        self.assertEqual(len(t["frames"]), 8)
        self.assertEqual(t["first"], -15)
        py = t["frames"][1]["labels"]
        # every column of the grid holds one residue
        for x in range(-15, 20):
            self.assertEqual(py[str(x)], str((x + 15) % 5))
        cpp = t["frames"][3]["labels"]
        self.assertEqual(cpp["-7"], "-2")
        self.assertEqual(sorted(t["frames"][3]["new"]),
                         [x for x in range(-15, 0) if x % 5])


if __name__ == "__main__":
    unittest.main()
