"""Lesson 5: the answers to "Try it yourself", each checked by running the
sieve's loop and recording what it does, or by brute force."""
import unittest

from cpmath.sieve import count_primes, crossings


def run_sieve(n):
    """m -> the values of p that cross m out, in order, from the loop of
    sieve() written out without any library function."""
    is_prime = [i >= 2 for i in range(n + 1)]
    by = {}
    p = 2
    while p * p <= n:
        if is_prime[p]:
            for m in range(p * p, n + 1, p):
                is_prime[m] = False
                by.setdefault(m, []).append(p)
        p += 1
    return by, is_prime


class TestExercises(unittest.TestCase):
    def test_1_three_times(self):
        by, _ = run_sieve(100)
        self.assertEqual(sorted(m for m, ps in by.items() if len(ps) == 3), [30, 60, 70, 84, 90])
        self.assertEqual(max(len(ps) for ps in by.values()), 3)
        self.assertEqual(by[42], [2, 3])

    def test_2_first_crossed_by_7(self):
        by, _ = run_sieve(120)
        self.assertEqual(sorted(m for m, ps in by.items() if ps[0] == 7), [49, 77, 91, 119])

    def test_3_writes_200(self):
        by, _ = run_sieve(200)
        self.assertEqual(sum(len(ps) for ps in by.values()), 232)
        primes = [p for p in range(2, 201) if all(p % d for d in range(2, p))]
        self.assertEqual(sum(len(range(2 * p, 201, p)) for p in primes), 323)

    def test_4_odd_only(self):
        # crossing only p*p, p*p + 2p, ... for odd p, after removing the
        # even numbers above 2, gives the same table
        for n in range(0, 2000):
            _, want = run_sieve(n)
            t = [i == 2 or (i >= 3 and i % 2 == 1) for i in range(n + 1)]
            p = 3
            while p * p <= n:
                if t[p]:
                    for m in range(p * p, n + 1, 2 * p):
                        t[m] = False
                p += 2
            self.assertEqual(t, want, n)

    def test_5_repeated_writes(self):
        # crossings() is checked against a counting run in test_sieve.py
        n = 10 ** 8
        writes, composites = crossings(n), n - 1 - count_primes(n)
        self.assertEqual((writes, composites), (242570204, 94238544))
        self.assertEqual(writes - composites, 148331660)


if __name__ == "__main__":
    unittest.main()
