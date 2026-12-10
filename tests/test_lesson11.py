"""Lesson 11: the answers to "Try it yourself", by brute force or on exact
integers."""
import math
import unittest


class TestExercises(unittest.TestCase):
    def test_1_congruent_to_8(self):
        self.assertEqual([x for x in (38, -22, 98, -53) if (x - 8) % 15 == 0], [38, -22, 98])

    def test_2_two_to_the_hundred(self):
        self.assertEqual(2 ** 100 % 7, 2)
        self.assertEqual(2 ** 3 % 7, 1)

    def test_3_digit_sum(self):
        for n in range(0, 100000):
            self.assertEqual(n % 9, sum(map(int, str(n))) % 9)

    def test_4_int_bounds(self):
        mod = 10 ** 9 + 7
        self.assertEqual(2 * (mod - 1), 2000000012)
        self.assertLessEqual(2 * (mod - 1), 2 ** 31 - 1)
        self.assertEqual(3 * (mod - 1), 3000000018)
        self.assertGreater(3 * (mod - 1), 2 ** 31 - 1)

    def test_5_subarrays(self):
        a = [2, -3, 5, -7, 1]
        subs = [a[l:r] for l in range(len(a)) for r in range(l + 1, len(a) + 1)
                if sum(a[l:r]) % 3 == 0]
        self.assertEqual(subs, [[2, -3, 5, -7], [-3], [-7, 1]])
        self.assertEqual([sum(a[:i]) % 3 for i in range(len(a) + 1)], [0, 2, 2, 1, 0, 1])

    def test_6_cancellation(self):
        self.assertEqual(1 * 2 % 12, 7 * 2 % 12)
        self.assertNotEqual(1 % 12, 7 % 12)
        self.assertEqual(12 // math.gcd(2, 12), 6)
        self.assertEqual((7 - 1) % 6, 0)


if __name__ == "__main__":
    unittest.main()
