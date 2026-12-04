"""Lesson 10: the answers to "Try it yourself", each checked on exact
factorials and binomials."""
import math
import unittest


def zeros(x, base):
    k = 0
    while x % base == 0:
        x //= base
        k += 1
    return k


class TestExercises(unittest.TestCase):
    def test_1_zeros_of_1000(self):
        f = math.factorial(1000)
        self.assertEqual(zeros(f, 10), 249)
        self.assertEqual(zeros(f, 12), 497)

    def test_2_skipped_counts(self):
        z = [zeros(math.factorial(n), 10) for n in range(0, 131)]
        self.assertEqual([k for k in range(30) if k not in z], [5, 11, 17, 23, 29])

    def test_3_seven_to_the_tenth(self):
        m = 7 ** 10
        self.assertEqual(next(n for n in range(1, 100) if math.factorial(n) % m == 0), 63)

    def test_4_bound_and_powers_of_two(self):
        # the exponent of p in n!, as the sum of the exponents in 1..n
        for p in (2, 3, 5, 7, 11):
            e = 0
            for n in range(1, 5001):
                e += zeros(n, p)
                self.assertLess(e * (p - 1), n, (n, p))
                if p == 2:
                    self.assertEqual(e == n - 1, n & (n - 1) == 0, n)
        self.assertEqual(zeros(math.factorial(1024), 2), 1023)

    def test_5_c_100_50(self):
        self.assertEqual(zeros(math.comb(100, 50), 2), 3)


if __name__ == "__main__":
    unittest.main()
