"""Lesson 3: every function against brute force, on many inputs."""
import math
import random
import unittest
from functools import reduce

from cpmath.gcd import euclid_steps
from cpmath.gcd_arrays import (count_subarrays_with_gcd, gcd_all,
                               gcd_without_each, prefix_gcds,
                               shifted_gcd, shortest_subarray_with_gcd_1,
                               subarray_gcd_counts, subarray_gcd_runs,
                               suffix_gcds)
from cpmath.subarray_gcd_trace import runs_trace

SEED = 20261203
PHI = (1 + 5 ** 0.5) / 2


def brute_gcd(nums):
    return reduce(math.gcd, nums, 0)


def arrays(count, n_max=12, v_max=60, seed=SEED):
    """Random arrays of positive integers, many sharing factors."""
    rng = random.Random(seed)
    out = []
    for _ in range(count):
        n = rng.randint(1, n_max)
        f = rng.choice((1, 1, 2, 6, 12))
        out.append([f * rng.randint(1, v_max) for _ in range(n)])
    return out


class TestWholeArray(unittest.TestCase):
    def test_gcd_all(self):
        self.assertEqual(gcd_all([]), 0)
        for a in arrays(3000):
            self.assertEqual(gcd_all(a), brute_gcd(a))
        self.assertEqual(gcd_all([0, 0, 6, -9]), 3)

    def test_prefix_suffix_without(self):
        for a in arrays(2000):
            n = len(a)
            pre, suf = prefix_gcds(a), suffix_gcds(a)
            for i in range(n + 1):
                self.assertEqual(pre[i], brute_gcd(a[:i]))
                self.assertEqual(suf[i], brute_gcd(a[i:]))
            self.assertEqual(gcd_without_each(a), [brute_gcd(a[:i] + a[i + 1:]) for i in range(n)])

    def test_gcd_of_pairwise_lcms_by_suffix_gcds(self):
        # The practice line for Codeforces 1349A: the gcd over pairs i < j
        # of lcm(a_i, a_j) equals the gcd over i of lcm(a_i, suf[i + 1]).
        for a in arrays(1500):
            if len(a) < 2:
                continue
            n = len(a)
            brute = brute_gcd([math.lcm(a[i], a[j]) for i in range(n) for j in range(i + 1, n)])
            suf = suffix_gcds(a)
            self.assertEqual(brute, brute_gcd([math.lcm(a[i], suf[i + 1]) for i in range(n - 1)]))

    def test_shifted_gcd(self):
        rng = random.Random(SEED)
        for a in arrays(1500):
            for _ in range(5):
                x = rng.randint(-50, 200)
                self.assertEqual(shifted_gcd(a, x), brute_gcd([v + x for v in a]), (a, x))

    def test_fold_steps_bound(self):
        # Total Euclid division steps of the left fold g = gcd(x, g) is at
        # most 2(n - 1) + log_phi(x_1 / final gcd), for positive inputs.
        rng = random.Random(SEED)
        cases = []
        for _ in range(400):
            n = rng.randint(2, 60)
            f = rng.getrandbits(rng.randint(1, 40)) + 1
            cases.append([f * (rng.getrandbits(rng.randint(1, 60)) + 1) for _ in range(n)])
        fib = [0, 1]
        while len(fib) < 95:
            fib.append(fib[-1] + fib[-2])
        cases.append(fib[92:1:-1])                   # F92, F91, ..., F2
        cases.append([2 ** 60 >> i for i in range(61)])
        for a in cases:
            g, total = a[0], 0
            for x in a[1:]:
                total += len(euclid_steps(x, g))
                g = math.gcd(x, g)
            bound = 2 * (len(a) - 1) + math.log(a[0] / g, PHI)
            self.assertLessEqual(total, bound + 1e-9, a[:5])


class TestSubarrays(unittest.TestCase):
    def test_runs_against_brute_force(self):
        for a in arrays(1500):
            for r, runs in subarray_gcd_runs(a):
                expect = [brute_gcd(a[l:r + 1]) for l in range(r + 1)]
                got = [None] * (r + 1)
                for g, lo, hi in runs:
                    for l in range(lo, hi + 1):
                        got[l] = g
                self.assertEqual(got, expect, (a, r))
                # strictly increasing, each dividing the next, and few of them
                gs = [g for g, _, _ in runs]
                self.assertTrue(all(x < y and y % x == 0 for x, y in zip(gs, gs[1:])))
                self.assertLessEqual(len(runs), 1 + math.log2(a[r]))
                self.assertEqual((runs[0][1], runs[-1][2]), (0, r))

    def test_counts(self):
        for a in arrays(800):
            n = len(a)
            brute = {}
            for l in range(n):
                for r in range(l, n):
                    g = brute_gcd(a[l:r + 1])
                    brute[g] = brute.get(g, 0) + 1
            self.assertEqual(subarray_gcd_counts(a), brute)
            for k in set(list(brute)[:3]) | {1, 2, 7}:
                self.assertEqual(count_subarrays_with_gcd(a, k), brute.get(k, 0))

    def test_shortest_gcd_1(self):
        for a in arrays(1500):
            n = len(a)
            lengths = [r - l + 1 for l in range(n) for r in range(l, n)
                       if brute_gcd(a[l:r + 1]) == 1]
            self.assertEqual(shortest_subarray_with_gcd_1(a), min(lengths) if lengths else None)

    def test_bound_is_reached(self):
        a = [2 ** i for i in range(21)]
        *_, (r, runs) = subarray_gcd_runs(a)
        self.assertEqual(len(runs), 21)

    def test_trace(self):
        t = runs_trace([24, 36, 12, 8, 6, 9, 30], 3)
        self.assertEqual(t["total"], count_subarrays_with_gcd([24, 36, 12, 8, 6, 9, 30], 3))
        self.assertEqual(len(t["frames"]), 8)


if __name__ == "__main__":
    unittest.main()
