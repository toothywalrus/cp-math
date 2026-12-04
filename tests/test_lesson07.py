"""Lesson 7: the answers to "Try it yourself", each checked by brute force."""
import math
import unittest

from cpmath.trial_division import factorize


def spf(m):
    return next(d for d in range(2, m + 1) if m % d == 0)


def big_omega(m):
    k = 0
    while m > 1:
        m //= spf(m)
        k += 1
    return k


class TestExercises(unittest.TestCase):
    def test_1_most_divisions(self):
        w = {x: big_omega(x) for x in range(2, 101)}
        self.assertEqual(max(w.values()), 6)
        self.assertEqual([x for x in w if w[x] == 6], [64, 96])

    def test_2_increasing_order(self):
        # with increasing p, the last prime to write m is the largest prime
        # p with p | m and p * p <= m
        def last_writer(m):
            ps = [p for p in range(2, math.isqrt(m) + 1) if m % p == 0 and spf(p) == p]
            return ps[-1] if ps else m
        self.assertEqual(last_writer(30), 5)
        bad = [m for m in range(2, 101) if last_writer(m) != spf(m)]
        self.assertEqual(len(bad), 25)
        self.assertEqual(bad[:3], [12, 18, 24])

    def test_3_sqrt_bound(self):
        # spf of a composite m is at most isqrt(m); below 2**32 that is < 2**16
        for m in range(4, 20000):
            if spf(m) != m:
                self.assertLessEqual(spf(m), math.isqrt(m))
        self.assertLess(math.isqrt(2 ** 32 - 1), 2 ** 16)

    def test_4_divisors_720720(self):
        self.assertEqual(sum(1 for k in range(1, 720721) if 720720 % k == 0), 240)

    def test_5_omega_19(self):
        # Omega(x) >= 19 needs x >= 2**19; check every candidate with
        # lesson 4's trial division, which does not use the table
        found = [x for x in range(2 ** 19, 10 ** 6 + 1)
                 if sum(e for _, e in factorize(x)) == 19]
        self.assertEqual(found, [524288, 786432])


if __name__ == "__main__":
    unittest.main()
