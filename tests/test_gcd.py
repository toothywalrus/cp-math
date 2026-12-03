"""Lesson 1: every function against brute force, on many inputs."""
import math
import random
import unittest

from cpmath.gcd import (euclid_steps, euclid_tiling, ext_gcd, ext_gcd_rows,
                        fib, gcd, lcm, solve_linear)

SEED = 20261203
SMALL = range(-40, 41)
PHI = (1 + 5 ** 0.5) / 2


def brute_gcd(a, b):
    if a == 0 and b == 0:
        return 0
    return max(d for d in range(1, max(abs(a), abs(b)) + 1)
               if a % d == 0 and b % d == 0)


def brute_lcm(a, b):
    if a == 0 or b == 0:
        return 0
    m = 1
    while m % a or m % b:
        m += 1
    return m


def big_pairs(n, bits=100):
    """Random pairs of every sign, some sharing a large factor."""
    rng = random.Random(SEED)
    out = []
    for _ in range(n):
        a = rng.getrandbits(rng.randint(1, bits)) * rng.choice((1, -1))
        b = rng.getrandbits(rng.randint(1, bits)) * rng.choice((1, -1))
        if rng.random() < 0.3:
            f = rng.getrandbits(rng.randint(1, bits // 2)) + 1
            a, b = a * f, b * f
        if rng.random() < 0.05:
            a = 0
        out.append((a, b))
    return out


class TestGcd(unittest.TestCase):
    def test_small_against_brute_force(self):
        for a in SMALL:
            for b in SMALL:
                self.assertEqual(gcd(a, b), brute_gcd(a, b), (a, b))

    def test_large_against_math_gcd(self):
        for a, b in big_pairs(5000):
            self.assertEqual(gcd(a, b), math.gcd(a, b), (a, b))

    def test_zero_and_signs(self):
        self.assertEqual(gcd(0, 0), 0)
        self.assertEqual(gcd(0, -5), 5)
        self.assertEqual(gcd(12, -18), 6)
        self.assertEqual(gcd(-12, -18), 6)


class TestLcm(unittest.TestCase):
    def test_small_against_brute_force(self):
        for a in SMALL:
            for b in SMALL:
                self.assertEqual(lcm(a, b), brute_lcm(a, b), (a, b))

    def test_large_against_math_lcm(self):
        for a, b in big_pairs(5000):
            self.assertEqual(lcm(a, b), math.lcm(a, b), (a, b))

    def test_gcd_times_lcm(self):
        for a, b in big_pairs(2000):
            self.assertEqual(gcd(a, b) * lcm(a, b), abs(a * b), (a, b))


class TestExtGcd(unittest.TestCase):
    def check(self, a, b):
        g, x, y = ext_gcd(a, b)
        self.assertEqual(g, math.gcd(a, b), (a, b))
        self.assertEqual(a * x + b * y, g, (a, b))

    def test_small(self):
        for a in SMALL:
            for b in SMALL:
                self.check(a, b)

    def test_large(self):
        for a, b in big_pairs(5000):
            self.check(a, b)

    def test_coefficients_stay_small(self):
        # For a, b >= 1: |x| <= b/g and |y| <= a/g, so x and y fit in the
        # same fixed-width type as a and b.
        pairs = [(a, b) for a in range(1, 150) for b in range(1, 150)]
        pairs += [(abs(a) or 1, abs(b) or 1) for a, b in big_pairs(5000)]
        for a, b in pairs:
            g, x, y = ext_gcd(a, b)
            self.assertLessEqual(abs(x) * g, b, (a, b, x, y))
            self.assertLessEqual(abs(y) * g, a, (a, b, x, y))

    def test_rows(self):
        for a in range(0, 60):
            for b in range(0, 60):
                rows = ext_gcd_rows(a, b)
                for q, r, x, y in rows:
                    self.assertEqual(a * x + b * y, r)
                self.assertEqual(rows[-1][1], 0)
                last = rows[-2]
                self.assertEqual(last[1], math.gcd(a, b))
                if (a, b) != (0, 0):
                    self.assertEqual(last[1:], ext_gcd(a, b))


class TestSolveLinear(unittest.TestCase):
    def test_against_brute_force(self):
        box = range(-30, 31)
        for a in range(-6, 7):
            for b in range(-6, 7):
                if a == 0 and b == 0:
                    continue
                for c in range(-12, 13):
                    found = {(x, y) for x in box for y in box if a * x + b * y == c}
                    sol = solve_linear(a, b, c)
                    if sol is None:
                        self.assertEqual(found, set(), (a, b, c))
                        continue
                    x0, y0, dx, dy = sol
                    self.assertEqual(a * x0 + b * y0, c)
                    if dx:
                        self.assertTrue(0 <= x0 < abs(dx))
                    made = {(x0 + k * dx, y0 - k * dy) for k in range(-200, 201)}
                    self.assertEqual({p for p in made if p[0] in box and p[1] in box},
                                     found, (a, b, c))

    def test_large(self):
        rng = random.Random(SEED)
        for a, b in big_pairs(2000, bits=60):
            if a == 0 and b == 0:
                continue
            c = math.gcd(a, b) * rng.randint(-10**6, 10**6) + rng.choice((0, 0, 1))
            sol = solve_linear(a, b, c)
            self.assertEqual(sol is None, c % math.gcd(a, b) != 0)
            if sol:
                x0, y0, dx, dy = sol
                for k in (-3, 0, 5):
                    self.assertEqual(a * (x0 + k * dx) + b * (y0 - k * dy), c)


class TestEuclidSteps(unittest.TestCase):
    def test_steps(self):
        for a in range(0, 80):
            for b in range(0, 80):
                steps = euclid_steps(a, b)
                for big, small, q, r in steps:
                    self.assertEqual(big, q * small + r)
                    self.assertTrue(0 <= r < small)
                last = steps[-1][1] if steps else a
                self.assertEqual(last, math.gcd(a, b))

    def test_lame_bound(self):
        # a > b >= 1 and n division steps imply b >= F(n+1), a >= F(n+2);
        # the smallest such a is F(n+2), and then b = F(n+1).
        N = 700
        smallest = {}
        for a in range(2, N):
            for b in range(1, a):
                n = len(euclid_steps(a, b))
                self.assertGreaterEqual(b, fib(n + 1), (a, b))
                self.assertGreaterEqual(a, fib(n + 2), (a, b))
                if n not in smallest:
                    smallest[n] = (a, [b])
                elif smallest[n][0] == a:
                    smallest[n][1].append(b)
        for n, (a, bs) in smallest.items():
            self.assertEqual((a, bs), (fib(n + 2), [fib(n + 1)]), n)
        self.assertEqual(max(smallest), 13)  # F(15) = 610 < 700 <= F(16)

    def test_step_count_bounds(self):
        pairs = [(a, b) for a in range(2, 400) for b in range(1, a)]
        pairs += [(max(abs(a), abs(b)) + 1, min(abs(a), abs(b)) or 1)
                  for a, b in big_pairs(5000, bits=200)]
        for a, b in pairs:
            n = len(euclid_steps(a, b))
            self.assertLessEqual(n, 5 * len(str(b)), (a, b))
            self.assertLessEqual(n, 1 + math.log(b, PHI) + 1e-9, (a, b))

    def test_remainder_halves_every_two_steps(self):
        # In the sequence a, b, r1, r2, ...: each term is less than half
        # the term two places before it.
        for a, b in [(a, b) for a in range(1, 300) for b in range(1, 300)] + big_pairs(3000):
            seq = [abs(a), abs(b)] + [r for _, _, _, r in euclid_steps(a, b)]
            seq = seq[1:] if abs(a) < abs(b) else seq  # after the swap step
            for i in range(len(seq) - 2):
                if seq[i] >= seq[i + 1] > 0:
                    self.assertLess(2 * seq[i + 2], seq[i], (a, b, seq))

    def test_fib_lower_bound(self):
        # F(k) >= phi^(k-2) for k >= 1 (the lesson proves it; this checks
        # the first 70 values in floating point, with a relative margin).
        for k in range(1, 70):
            self.assertGreaterEqual(fib(k), PHI ** (k - 2) * (1 - 1e-12), k)

    def test_fib_worst_case_steps(self):
        for n in range(1, 90):
            self.assertEqual(len(euclid_steps(fib(n + 2), fib(n + 1))), n)


class TestTiling(unittest.TestCase):
    def check(self, a, b):
        trace = euclid_tiling(a, b)
        steps = euclid_steps(a, b)
        frames = trace["frames"]
        self.assertEqual(len(frames), len(steps) + 1)
        for f in frames:
            area = sum(s * s for _, _, s, _ in f["squares"])
            if f["rest"]:
                x, y, w, h = f["rest"]
                area += w * h
            self.assertEqual(area, a * b)
            for x, y, s, _ in f["squares"]:
                self.assertTrue(0 <= x and x + s <= a and 0 <= y and y + s <= b)
        final = frames[-1]
        self.assertIsNone(final["rest"])
        self.assertEqual(len(final["squares"]), sum(q for _, _, q, _ in steps))
        self.assertEqual(final["squares"][-1][2], math.gcd(a, b))
        # no two squares overlap: paint the grid (small sizes only)
        if a * b <= 4000:
            grid = [[0] * a for _ in range(b)]
            for x, y, s, _ in final["squares"]:
                for yy in range(y, y + s):
                    for xx in range(x, x + s):
                        grid[yy][xx] += 1
            self.assertTrue(all(c == 1 for row in grid for c in row), (a, b))

    def test_tiling(self):
        for a in range(1, 70):
            for b in range(1, a + 1):
                self.check(a, b)

    def test_figure_examples(self):
        self.check(75, 27)
        self.check(34, 21)


if __name__ == "__main__":
    unittest.main()
