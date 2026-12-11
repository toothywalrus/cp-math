"""Lesson 16: the answers to "Try it yourself", by search."""
import unittest


class TestExercises(unittest.TestCase):
    def test_1(self):
        self.assertEqual([x for x in range(900) if x % 4 == 1 and x % 9 == 2 and x % 25 == 3], [353])

    def test_2(self):
        self.assertEqual([x for x in range(30) if x % 10 == 3 and x % 15 == 8], [23])

    def test_3(self):
        self.assertEqual([x for x in range(30) if x % 6 == 1 and x % 10 == 2], [])

    def test_4(self):
        found = [x for x in range(1, 1000) if all(x % k == 1 for k in range(2, 7)) and x % 7 == 0]
        self.assertEqual(found[:2], [301, 721])
        self.assertEqual(found[1] - found[0], 420)

    def test_5(self):
        self.assertEqual([x for x in range(15) if x * x % 15 == 1], [1, 4, 11, 14])
        self.assertEqual([x for x in range(3) if x * x % 3 == 1], [1, 2])
        self.assertEqual([x for x in range(5) if x * x % 5 == 1], [1, 4])


if __name__ == "__main__":
    unittest.main()
