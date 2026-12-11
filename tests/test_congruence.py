"""Lesson 15: linear congruences against a search over all residues."""
import math
import random
import unittest

from cpmath.congruence_trace import congruence_trace
from cpmath.congruence import (congruence_solutions, count_solutions_in_range, solve_congruence,
                               solve_congruence_bezout, step_cycles)

SEED = 20261215


class TestCongruence(unittest.TestCase):
    def test_against_search(self):
        # every m in 1..40 and a, b in -40..40: the solutions in [0, m) are
        # gcd(a, m) residues step = m / gcd apart when gcd | b, else none
        for m in range(1, 41):
            for a in range(-40, 41):
                g = math.gcd(a, m)
                for b in range(-40, 41):
                    found = [x for x in range(m) if (a * x - b) % m == 0]
                    self.assertEqual(congruence_solutions(a, b, m), found, (a, b, m))
                    sol = solve_congruence(a, b, m)
                    self.assertEqual(sol, solve_congruence_bezout(a, b, m), (a, b, m))
                    if b % g:
                        self.assertIsNone(sol)
                        self.assertEqual(found, [])
                    else:
                        self.assertEqual(len(found), g)
                        self.assertEqual(sol, (found[0], m // g))

    def test_large(self):
        rng = random.Random(SEED)
        for _ in range(3000):
            m = rng.randint(1, 2 ** rng.randint(1, 100))
            g0 = rng.choice([1, 1, 2, 3, 6, rng.randint(1, 1000)])
            a = rng.randint(-2 ** 100, 2 ** 100) * g0
            b = rng.randint(-2 ** 100, 2 ** 100) * rng.choice([1, g0])
            sol = solve_congruence(a, b, m)
            g = math.gcd(a, m)
            self.assertEqual(sol is None, b % g != 0)
            self.assertEqual(sol, solve_congruence_bezout(a, b, m))
            if sol:
                x0, step = sol
                self.assertEqual(step, m // g)
                self.assertTrue(0 <= x0 < step)
                self.assertEqual((a * x0 - b) % m, 0)
                self.assertEqual((a * (x0 + 7 * step) - b) % m, 0)

    def test_count_in_range(self):
        rng = random.Random(SEED)
        for _ in range(3000):
            m = rng.randint(1, 60)
            a, b = rng.randint(-100, 100), rng.randint(-100, 100)
            lo = rng.randint(-200, 200)
            hi = lo + rng.randint(-5, 300)
            brute = sum(1 for x in range(lo, hi + 1) if (a * x - b) % m == 0)
            self.assertEqual(count_solutions_in_range(a, b, m, lo, hi), brute, (a, b, m, lo, hi))

    def test_step_cycles(self):
        for m in range(1, 61):
            for a in range(-70, 71):
                g = math.gcd(a, m)
                cycles = step_cycles(a, m)
                self.assertEqual(len(cycles), g)
                self.assertTrue(all(len(c) == m // g for c in cycles))
                for c in cycles:
                    self.assertEqual({x % g for x in c}, {c[0] % g})
                self.assertEqual(sorted(x for c in cycles for x in c), list(range(m)))

    def test_trace(self):
        for a, b, m in ((12, 18, 30), (7, 3, 26), (6, 4, 10), (9, 6, 12)):
            t = congruence_trace(a, b, m)
            self.assertEqual(t["solutions"], [x for x in range(m) if a * x % m == b])
            self.assertEqual(len(t["frames"]), len(t["solutions"]) + 3)


if __name__ == "__main__":
    unittest.main()
