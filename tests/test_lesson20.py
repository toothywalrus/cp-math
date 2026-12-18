"""Lesson 20: the answers to "Try it yourself", on exact integers."""
import math
import unittest

from cpmath.trial_division import primes_by_trial


class TestExercises(unittest.TestCase):
    def test_1(self):
        self.assertEqual(math.comb(100, 50) % 5, 1)
        self.assertEqual(math.comb(100, 37) % 5, 0)

    def test_2(self):
        odd = [k for k in range(101) if math.comb(100, k) % 2]
        self.assertEqual(odd, [0, 4, 32, 36, 64, 68, 96, 100])
        self.assertEqual(101 - len(odd), 93)

    def test_3(self):
        # rows with no entry divisible by p: n = a p^e - 1 with 1 <= a < p, e >= 0
        for p in (2, 3, 5, 7):
            want = {a * p ** e - 1 for a in range(1, p) for e in range(9)}
            for n in range(400):
                self.assertEqual(all(math.comb(n, k) % p for k in range(n + 1)), n in want, (n, p))

    def test_4(self):
        for p in primes_by_trial(13):
            for n in range(25):
                for k in range(n + 1):
                    self.assertEqual((math.comb(p * n, p * k) - math.comb(n, k)) % p, 0)

    def test_5(self):
        self.assertEqual(math.comb(50, 20) % 3, 1)
        self.assertEqual(math.comb(50, 20) % 5, 0)
        self.assertEqual(math.comb(50, 20) % 15, 10)


if __name__ == "__main__":
    unittest.main()
