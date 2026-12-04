"""Lesson 8: the answers to "Try it yourself", each checked by brute force
or by running the loop."""
import unittest
from math import isqrt

from cpmath.lesson08 import segment_without_max
from cpmath.segmented import segment_flags, segment_writes
from cpmath.sieve import primes_up_to


def brute_is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


class TestExercises(unittest.TestCase):
    def test_1_three_primes(self):
        # crossed by three base primes p | m with p * p <= m, base = 2..11
        base = [2, 3, 5, 7, 11]
        three = [m for m in range(100, 160)
                 if sum(1 for p in base if m % p == 0 and p * p <= m) == 3]
        self.assertEqual(three, [105, 120, 126, 132, 140, 150, 154])
        self.assertFalse(any(sum(1 for p in base if m % p == 0) >= 4 for m in range(100, 160)))

    def test_2_without_max(self):
        bad = segment_without_max(2, 30)
        self.assertEqual([m for m in range(2, 31) if bad[m - 2]], [7, 11, 13, 17, 19, 23, 29])

    def test_3_primes_to_100(self):
        base = primes_up_to(100)
        # every window inside [2, 10200] is right with the primes up to 100
        flags = segment_flags(2, 10200, base)
        self.assertEqual([m for m in range(2, 10201) if flags[m - 2]],
                         [m for m in range(2, 10201) if brute_is_prime(m)])
        # 10201 = 101 * 101 is the first number they get wrong
        self.assertEqual(segment_flags(10201, 10201, base)[0], 1)
        self.assertFalse(brute_is_prime(10201))

    def test_4_idle_primes(self):
        writes, idle = segment_writes(10 ** 14, 10 ** 14 + 10 ** 6)
        self.assertEqual(idle, 432059)
        # a prime p <= 10**6 + 1 always has a multiple among 10**6 + 1 numbers
        lo, hi = 10 ** 14, 10 ** 14 + 10 ** 6
        for p in primes_up_to(10 ** 6 + 1)[::97]:
            self.assertTrue(any((lo + k) % p == 0 for k in range(p)))

    def test_5_slices(self):
        n, block = 10 ** 9, 1 << 20
        self.assertEqual(len(range(0, n + 1, block)), 954)
        base = primes_up_to(isqrt(n))
        self.assertEqual(len(base), 3401)
        slices = sum(sum(1 for p in base if p * p <= min(lo + block - 1, n))
                     for lo in range(0, n + 1, block))
        self.assertEqual(slices, 2250723)


if __name__ == "__main__":
    unittest.main()
