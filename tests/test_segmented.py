"""Lesson 8: the segmented sieve against brute force, against lesson 5's
sieve and against lesson 4's trial division."""
import random
import unittest
from math import isqrt

from cpmath.segmented import (count_primes_segmented, first_multiple, primes_in_range,
                              segment, segment_flags, segment_writes)
from cpmath.segmented_trace import segmented_trace
from cpmath.sieve import count_primes, primes_up_to, sieve_flags
from cpmath.trial_division import is_prime

SEED = 20261204


def brute_is_prime(n):
    return n >= 2 and all(n % d for d in range(2, n))


BRUTE = [brute_is_prime(n) for n in range(401)]


class TestWindows(unittest.TestCase):
    def test_every_small_window(self):
        # every 0 <= lo <= hi <= 300: windows holding 0, 1 and base primes
        for hi in range(0, 301):
            for lo in range(0, hi + 1):
                want = BRUTE[lo:hi + 1]
                self.assertEqual(segment(lo, hi), want, (lo, hi))
                self.assertEqual(list(segment_flags(lo, hi)), [int(b) for b in want], (lo, hi))
                self.assertEqual(primes_in_range(lo, hi),
                                 [m for m in range(lo, hi + 1) if BRUTE[m]], (lo, hi))

    def test_random_windows_against_sieve(self):
        # 200 random windows below 10**7, of up to 10**4 numbers
        flags = sieve_flags(10 ** 7)
        rng = random.Random(SEED)
        for _ in range(200):
            lo = rng.randint(0, 10 ** 7 - 1)
            hi = min(10 ** 7, lo + rng.randint(0, 10 ** 4))
            self.assertEqual(segment_flags(lo, hi), flags[lo:hi + 1], (lo, hi))

    def test_large_window_against_trial_division(self):
        # every number in [10**12, 10**12 + 3000] by lesson 4's is_prime
        lo, hi = 10 ** 12, 10 ** 12 + 3000
        self.assertEqual(primes_in_range(lo, hi),
                         [m for m in range(lo, hi + 1) if is_prime(m)])

    def test_plain_equals_slices(self):
        rng = random.Random(SEED)
        for _ in range(50):
            lo = rng.randint(0, 10 ** 9)
            hi = lo + rng.randint(0, 2000)
            self.assertEqual(segment(lo, hi), [bool(b) for b in segment_flags(lo, hi)], (lo, hi))

    def test_first_multiple(self):
        for p in primes_up_to(50):
            for lo in range(0, 3000):
                s = first_multiple(p, lo)
                self.assertEqual(s % p, 0)
                self.assertGreaterEqual(s, max(lo, p * p))
                self.assertLess(s - p, max(lo, p * p))


class TestBlocks(unittest.TestCase):
    def test_counts(self):
        for n in range(0, 400):
            for block in (1, 2, 7, 64):
                self.assertEqual(count_primes_segmented(n, block), sum(BRUTE[:n + 1]), (n, block))
        for block in (1000, 4096, 1 << 20):
            self.assertEqual(count_primes_segmented(10 ** 6, block), count_primes(10 ** 6))
        self.assertEqual(count_primes_segmented(10 ** 7), 664579)


class TestWrites(unittest.TestCase):
    def counted(self, lo, hi):
        """Run segment()'s loop and count its writes and idle primes."""
        writes = idle = 0
        for p in primes_up_to(isqrt(hi)):
            k = 0
            for m in range(first_multiple(p, lo), hi + 1, p):
                k += 1
            writes += k
            idle += k == 0
        return writes, idle

    def test_against_loop(self):
        rng = random.Random(SEED)
        for _ in range(100):
            lo = rng.randint(0, 10 ** 8)
            hi = lo + rng.randint(0, 500)
            self.assertEqual(segment_writes(lo, hi), self.counted(lo, hi), (lo, hi))


class TestTrace(unittest.TestCase):
    def test_trace(self):
        t = segmented_trace(100, 159)
        self.assertEqual(t["primes"], [m for m in range(100, 160) if BRUTE[m]])
        self.assertEqual(t["base"], [2, 3, 5, 7, 11])
        labels = t["frames"][-1]["labels"]
        for m in range(100, 160):
            want = [p for p in t["base"] if m % p == 0 and m >= p * p]
            self.assertEqual(labels.get(str(m), ""), " ".join(map(str, want)), m)


if __name__ == "__main__":
    unittest.main()
