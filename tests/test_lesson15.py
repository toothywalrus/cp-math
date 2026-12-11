"""Lesson 15: the answers to "Try it yourself", by search over the residues."""
import math
import unittest


class TestExercises(unittest.TestCase):
    def test_1(self):
        self.assertEqual([x for x in range(35) if (15 * x - 25) % 35 == 0], [4, 11, 18, 25, 32])
        self.assertEqual(3 * 5 % 7, 1)                          # 5 is the inverse of 3 mod 7

    def test_2(self):
        counts = {b: sum(1 for x in range(15) if 6 * x % 15 == b) for b in range(15)}
        self.assertEqual({b for b, c in counts.items() if c}, {0, 3, 6, 9, 12})
        self.assertTrue(all(c == 3 for c in counts.values() if c))

    def test_3(self):
        self.assertEqual(sum(1 for x in range(1, 1001) if (14 * x - 6) % 22 == 0), 91)
        self.assertEqual(7 * 8 % 11, 1)

    def test_4(self):
        seen, x, steps = [], 0, 0
        while True:
            seen.append(x)
            x, steps = (x + 15) % 36, steps + 1
            if x == 0:
                break
        self.assertEqual(steps, 12)
        self.assertEqual(sorted(seen), list(range(0, 36, 3)))

    def test_5(self):
        for m in range(1, 61):
            for a in range(m):
                onto = {a * x % m for x in range(m)} == set(range(m))
                self.assertEqual(onto, math.gcd(a, m) == 1, (a, m))


if __name__ == "__main__":
    unittest.main()
