"""Lesson 9: the answers to "Try it yourself", each checked by brute force."""
import math
import unittest


def d(n):
    return sum(1 for k in range(1, n + 1) if n % k == 0)


def sigma(n):
    total, k = 0, 1
    while k * k <= n:
        if n % k == 0:
            total += k + (n // k if k * k != n else 0)
        k += 1
    return total


class TestExercises(unittest.TestCase):
    def test_1_odd_count_is_square(self):
        self.assertEqual([m for m in range(1, 31) if d(m) % 2], [1, 4, 9, 16, 25])
        for m in range(1, 3000):
            self.assertEqual(d(m) % 2 == 1, math.isqrt(m) ** 2 == m, m)

    def test_2_smallest_with_12_and_16(self):
        self.assertEqual(next(n for n in range(1, 10 ** 4) if d(n) == 12), 60)
        self.assertEqual(next(n for n in range(1, 10 ** 4) if d(n) == 16), 120)

    def test_3_odd_sigma(self):
        def square(m):
            return math.isqrt(m) ** 2 == m
        for n in range(1, 20001):
            self.assertEqual(sigma(n) % 2 == 1, square(n) or (n % 2 == 0 and square(n // 2)), n)
        # up to 10**6: the squares and twice the squares
        self.assertEqual(math.isqrt(10 ** 6) + math.isqrt(10 ** 6 // 2), 1707)

    def test_4_most_divisors_to_10_4(self):
        counts = [d(n) for n in range(1, 10 ** 4 + 1)]
        self.assertEqual(max(counts), 64)
        self.assertEqual([n for n in range(1, 10 ** 4 + 1) if counts[n - 1] == 64], [7560, 9240])

    def test_5_perfect_13(self):
        n = 2 ** 12 * (2 ** 13 - 1)
        self.assertEqual(n, 33550336)
        self.assertTrue(all((2 ** 13 - 1) % q for q in range(2, 91)))   # 8191 is prime
        self.assertEqual(sigma(n), 2 * n)


if __name__ == "__main__":
    unittest.main()
