"""Lesson 19: Pascal's triangle mod m, stars and bars and Catalan numbers
against math.comb and enumeration."""
import math
import unittest
from itertools import product

from cpmath.pascal import (catalan, catalan_mod_prime, catalan_table, pascal_row, pascal_rows,
                           stars_and_bars)
from cpmath.pascal_trace import pascal_trace

MOD = 10 ** 9 + 7


def balanced(n):
    """Every string of n '(' and n ')' whose prefixes never close more than
    they open, by trying all 2^(2n) strings."""
    out = []
    for s in product("()", repeat=2 * n):
        depth = 0
        for c in s:
            depth += 1 if c == "(" else -1
            if depth < 0:
                break
        else:
            if depth == 0:
                out.append("".join(s))
    return out


class TestPascal(unittest.TestCase):
    def test_rule(self):
        for n in range(1, 201):
            for k in range(1, n):
                self.assertEqual(math.comb(n, k), math.comb(n - 1, k - 1) + math.comb(n - 1, k))

    def test_rows_mod_m(self):
        # every n <= 60 and every modulus m <= 40, prime or not
        for m in range(1, 41):
            rows = pascal_rows(60, m)
            for n in range(61):
                self.assertEqual(rows[n], [math.comb(n, k) % m for k in range(n + 1)], (n, m))

    def test_one_row(self):
        for m in (1, 2, 6, 10, 12, 10 ** 9, MOD):
            rows = pascal_rows(80, m)
            for n in range(81):
                self.assertEqual(pascal_row(n, m), rows[n])
        self.assertEqual(pascal_row(1000, 10 ** 9), [math.comb(1000, k) % 10 ** 9 for k in range(1001)])


class TestStarsAndBars(unittest.TestCase):
    def test_against_enumeration(self):
        # ordered sums of k non-negative parts equal to n, for n <= 8, k <= 5
        for n in range(9):
            for k in range(6):
                count = sum(1 for xs in product(range(n + 1), repeat=k) if sum(xs) == n)
                self.assertEqual(stars_and_bars(n, k), count, (n, k))
                positive = sum(1 for xs in product(range(1, n + 1), repeat=k) if sum(xs) == n)
                if k >= 1 and n >= 1:
                    self.assertEqual(positive, math.comb(n - 1, k - 1), (n, k))
                    self.assertEqual(positive, stars_and_bars(n - k, k) if n >= k else 0)

    def test_multisets(self):
        # multisets of size r from s kinds = non-decreasing sequences
        for s in range(1, 7):
            for r in range(7):
                seqs = sum(1 for xs in product(range(s), repeat=r) if list(xs) == sorted(xs))
                self.assertEqual(seqs, stars_and_bars(r, s))


class TestCatalan(unittest.TestCase):
    def test_parentheses(self):
        for n in range(11):
            self.assertEqual(len(balanced(n)), catalan(n))

    def test_reflection(self):
        # paths of n up and n down steps that go below 0: C(2n, n + 1)
        for n in range(11):
            bad = 0
            for s in product((1, -1), repeat=2 * n):
                if sum(s) != 0:
                    continue
                h = 0
                for x in s:
                    h += x
                    if h < 0:
                        bad += 1
                        break
            self.assertEqual(bad, math.comb(2 * n, n + 1))

    def test_formulas(self):
        for n in range(300):
            c = catalan(n)
            self.assertEqual(c * (n + 1), math.comb(2 * n, n))
            if n >= 1:
                self.assertEqual(c, sum(catalan(j) * catalan(n - 1 - j) for j in range(n)))

    def test_mod(self):
        for m in (1, 2, 4, 6, 10, 12, 100, 2 ** 32, 10 ** 9, MOD):
            self.assertEqual(catalan_table(200, m), [catalan(n) % m for n in range(201)])
        for n in range(300):
            self.assertEqual(catalan_mod_prime(n, MOD), catalan(n) % MOD)
        for p in (3, 5, 7, 11, 13, 101):
            for n in range((p - 1) // 2 + 1):           # 2n < p
                self.assertEqual(catalan_mod_prime(n, p), catalan(n) % p)


class TestTrace(unittest.TestCase):
    def test_trace(self):
        t = pascal_trace(9, 6)
        self.assertEqual(t["rows"], pascal_rows(9, 6))
        self.assertEqual(len(t["frames"]), 10)


if __name__ == "__main__":
    unittest.main()
