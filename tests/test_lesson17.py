"""Lesson 17: the answers to "Try it yourself", by search."""
import math
import unittest


def orders(m):
    """The order of each unit mod m, by multiplying."""
    out = {}
    for a in range(1, m):
        if math.gcd(a, m) == 1:
            k, x = 1, a % m
            while x != 1:
                x, k = x * a % m, k + 1
            out[a] = k
    return out


class TestExercises(unittest.TestCase):
    def test_1(self):
        self.assertEqual(orders(11)[2], 10)
        self.assertEqual(orders(17)[2], 8)

    def test_2(self):
        o = orders(23)
        roots = [g for g in o if o[g] == 22]
        self.assertEqual(len(roots), 10)
        self.assertEqual(roots[0], 5)
        self.assertEqual([o[2], o[3], o[4]], [11, 11, 11])

    def test_3(self):
        self.assertEqual([x for x in range(16) if pow(3, x, 17) == 11], [7])
        self.assertEqual([pow(3, j, 17) for j in range(5)], [1, 3, 9, 10, 13])
        self.assertEqual(pow(3, 5, 17), 5)
        self.assertEqual(pow(5, -1, 17), 7)
        self.assertEqual(11 * 7 % 17, 9)

    def test_4(self):
        # g**k is a primitive root mod p exactly when gcd(k, p - 1) = 1
        for p in (7, 11, 13, 23, 29, 31, 101):
            o = orders(p)
            g = min(a for a in o if o[a] == p - 1)
            for k in range(1, p):
                self.assertEqual(o[pow(g, k, p)] == p - 1, math.gcd(k, p - 1) == 1)

    def test_5(self):
        self.assertEqual(orders(41)[10], 5)
        self.assertEqual(str(10 ** 15 // 41), "24390243902439")   # 1/41 = 0.0243902439...
        self.assertEqual((10 ** 5 - 1) // 41, 2439)
        self.assertEqual((10 ** 5 - 1) % 41, 0)


if __name__ == "__main__":
    unittest.main()
