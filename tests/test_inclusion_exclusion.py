"""Lesson 21: inclusion-exclusion against enumeration."""
import math
import random
import unittest
from itertools import combinations, permutations, product

from cpmath.inclusion_exclusion import (bounded_sums, count_coprime, count_divisible_by_any,
                                        derangement_table, derangements, signed_products, surjections)
from cpmath.inclusion_exclusion_trace import inclusion_exclusion_trace
from cpmath.totient import phi


class TestInclusionExclusion(unittest.TestCase):
    def test_theorem_on_random_sets(self):
        # the statement itself: elements in none of r random subsets of 0..29
        rng = random.Random(21)
        for _ in range(300):
            sets = [{x for x in range(30) if rng.random() < 0.4} for _ in range(rng.randint(0, 6))]
            none = sum(1 for x in range(30) if not any(x in s for s in sets))
            total = 0
            for size in range(len(sets) + 1):
                for chosen in combinations(sets, size):
                    inter = set(range(30)).intersection(*chosen)
                    total += (-1) ** size * len(inter)
            self.assertEqual(total, none)

    def test_signed_products(self):
        self.assertEqual(signed_products([]), [1])
        self.assertEqual(signed_products([2, 3, 5]), [1, -2, -3, 6, -5, 10, 15, -30])

    def test_coprime_every_small_case(self):
        # every n <= 60; ranges within -10..60 from every seventh start to every end
        for n in range(1, 61):
            good = [math.gcd(x, n) == 1 for x in range(-10, 61)]
            for lo in range(-10, 61, 7):
                for hi in range(lo - 1, 61):
                    self.assertEqual(count_coprime(lo, hi, n), sum(good[lo + 10:hi + 11]), (lo, hi, n))

    def test_coprime_random(self):
        rng = random.Random(22)
        for _ in range(100):
            n, lo = rng.randint(1, 10 ** 6), rng.randint(1, 10 ** 12)
            hi = lo + rng.randrange(2000)
            self.assertEqual(count_coprime(lo, hi, n),
                             sum(1 for x in range(lo, hi + 1) if math.gcd(x, n) == 1))

    def test_coprime_is_phi(self):
        for n in range(1, 2000):
            self.assertEqual(count_coprime(1, n, n), phi(n))

    def test_divisible_by_any(self):
        rng = random.Random(23)
        for _ in range(500):
            ds = [rng.randint(1, 30) for _ in range(rng.randint(0, 6))]
            N = rng.randrange(400)
            self.assertEqual(count_divisible_by_any(N, ds),
                             sum(1 for x in range(1, N + 1) if any(x % d == 0 for d in ds)), (N, ds))

    def test_derangements(self):
        for n in range(9):
            count = sum(1 for p in permutations(range(n)) if all(p[i] != i for i in range(n)))
            self.assertEqual(derangements(n), count)
        for n in range(200):
            self.assertEqual(derangements(n), sum((-1) ** j * math.comb(n, j) * math.factorial(n - j)
                                                  for j in range(n + 1)))
        for m in (1, 2, 12, 97, 10 ** 9 + 7):
            self.assertEqual(derangement_table(199, m), [derangements(n) % m for n in range(200)])

    def test_surjections(self):
        for n in range(8):
            for k in range(6):
                count = sum(1 for f in product(range(k), repeat=n) if len(set(f)) == k)
                self.assertEqual(surjections(n, k), count, (n, k))

    def test_bounded_sums(self):
        for k in range(1, 6):
            for c in range(5):
                for n in range(k * c + 3):
                    count = sum(1 for xs in product(range(c + 1), repeat=k) if sum(xs) == n)
                    self.assertEqual(bounded_sums(n, k, c), count, (n, k, c))

    def test_trace(self):
        t = inclusion_exclusion_trace(40, [2, 3, 5])
        self.assertEqual(len(t["frames"]), 1 + 7 + 1)
        self.assertEqual(t["total"], count_coprime(1, 40, 30))


if __name__ == "__main__":
    unittest.main()
