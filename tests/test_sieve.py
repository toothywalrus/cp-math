"""Lesson 5: the sieve against brute force and against lesson 4's trial
division."""
import math
import random
import unittest

from cpmath.sieve import count_primes, crossings, primes_up_to, sieve, sieve_flags
from cpmath.sieve_trace import sieve_trace
from cpmath.trial_division import is_prime, primes_by_trial

SEED = 20261204
LIMIT = 3000


def brute_is_prime(n):
    return n >= 2 and all(n % d for d in range(2, n))


BRUTE = [brute_is_prime(n) for n in range(LIMIT + 1)]


class TestSieve(unittest.TestCase):
    def test_every_small_n_against_brute_force(self):
        # every n from 0 to 400, the whole table each time
        for n in range(0, 401):
            want = BRUTE[:n + 1]
            self.assertEqual(sieve(n), want, n)
            self.assertEqual(list(sieve_flags(n)), [int(b) for b in want], n)
            self.assertEqual(primes_up_to(n), [i for i in range(n + 1) if want[i]], n)
            self.assertEqual(count_primes(n), sum(want), n)

    def test_up_to_limit(self):
        self.assertEqual(sieve(LIMIT), BRUTE)

    def test_against_trial_division(self):
        # up to 10**6 against lesson 4's primes_by_trial
        self.assertEqual(primes_up_to(10 ** 6), primes_by_trial(10 ** 6))
        # random n up to 10**5, each table against is_prime
        rng = random.Random(SEED)
        for _ in range(20):
            n = rng.randint(0, 10 ** 5)
            self.assertEqual(sieve(n), [is_prime(i) for i in range(n + 1)], n)
            self.assertEqual(list(sieve_flags(n)), [int(is_prime(i)) for i in range(n + 1)], n)

    def test_known_counts(self):
        # pi(10^k), checked above against trial division up to 10^6
        for k, pi in ((1, 4), (2, 25), (3, 168), (4, 1229), (5, 9592), (6, 78498), (7, 664579)):
            self.assertEqual(count_primes(10 ** k), pi)


class TestCrossings(unittest.TestCase):
    def counted(self, n, start):
        """Run the sieve and count its writes one by one."""
        writes = 0
        if start == "square":
            is_prime = [i >= 2 for i in range(n + 1)]
            p = 2
            while p * p <= n:
                if is_prime[p]:
                    for m in range(p * p, n + 1, p):
                        is_prime[m] = False
                        writes += 1
                p += 1
        else:
            for p in range(2, n // 2 + 1):
                if BRUTE[p]:
                    writes += len(range(2 * p, n + 1, p))
        return writes

    def test_against_counting(self):
        for n in range(0, 600):
            self.assertEqual(crossings(n), self.counted(n, "square"), n)
            self.assertEqual(crossings(n, "double"), self.counted(n, "double"), n)

    def test_bound(self):
        # writes <= n * sum(1/p for p <= sqrt n), and at least the composites
        for n in range(4, LIMIT, 7):
            bound = n * sum(1 / p for p in range(2, math.isqrt(n) + 1) if BRUTE[p])
            self.assertLessEqual(crossings(n), bound + 1e-9, n)
            self.assertGreaterEqual(crossings(n), n - 1 - sum(BRUTE[:n + 1]), n)


class TestTrace(unittest.TestCase):
    def test_trace(self):
        t = sieve_trace(60)
        self.assertEqual(t["primes"], primes_up_to(60))
        self.assertEqual(t["writes"], crossings(60))
        self.assertEqual(t["composites"], 60 - 1 - len(t["primes"]))
        self.assertEqual(t["frames"][-1]["crossed"], [m for m in range(4, 61) if not BRUTE[m]])


if __name__ == "__main__":
    unittest.main()
