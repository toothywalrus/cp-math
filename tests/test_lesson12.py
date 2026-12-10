"""Lesson 12: the answers to "Try it yourself", by brute force or on exact
integers."""
import unittest


def count_steps(n):
    """pow_mod's squarings and multiplications into result for exponent n."""
    sq = mul = 0
    while n:
        mul += n & 1
        sq += 1
        n >>= 1
    return sq, mul


def fibs(n):
    f = [0, 1]
    while len(f) <= n:
        f.append(f[-1] + f[-2])
    return f


class TestExercises(unittest.TestCase):
    def test_1_thousand(self):
        self.assertEqual(bin(1000)[2:], "1111101000")
        self.assertEqual(count_steps(1000), (10, 6))

    def test_2_most_and_fewest(self):
        for k in range(1, 20):
            counts = [count_steps(n)[1] for n in range(2 ** (k - 1), 2 ** k)]
            self.assertEqual(max(counts), k)
            self.assertEqual(counts.index(max(counts)), len(counts) - 1)        # only 2**k - 1
            self.assertEqual(counts.count(1), 1)                                 # only 2**(k - 1)
            self.assertEqual(counts[0], 1)

    def test_3_matrix(self):
        f = fibs(12)
        M = [[1, 1], [1, 0]]
        P = [[1, 0], [0, 1]]
        for _ in range(10):
            P = [[sum(P[i][t] * M[t][j] for t in range(2)) for j in range(2)] for i in range(2)]
        self.assertEqual(P, [[f[11], f[10]], [f[10], f[9]]])
        self.assertEqual(f[10], 55)

    def test_4_last_digits(self):
        f = fibs(1000)
        self.assertEqual((f[60] % 10, f[61] % 10), (0, 1))
        self.assertEqual(next(k for k in range(1, 100) if (f[k] % 10, f[k + 1] % 10) == (0, 1)), 60)
        self.assertTrue(all(f[n] % 10 == f[n + 60] % 10 for n in range(900)))

    def test_5_power_of_ten_exponent(self):
        self.assertEqual(pow(3, 10 ** 21, 1000), 1)
        self.assertEqual(pow(3, 100, 1000), 1)

    def test_6_doubling(self):
        f = fibs(400)
        for k in range(0, 199):
            self.assertEqual(f[2 * k], f[k] * (2 * f[k + 1] - f[k]))
            self.assertEqual(f[2 * k + 1], f[k] ** 2 + f[k + 1] ** 2)


if __name__ == "__main__":
    unittest.main()
