"""LeetCode 365, Water and Jug Problem.

Lesson 1 (Bezout): the amounts that can be measured are the multiples of
gcd(x, y) up to x + y."""
from cpmath.gcd import gcd

LESSON = 1
TITLE = "LeetCode 365. Water and Jug Problem"
URL = "https://leetcode.com/problems/water-and-jug-problem/"


def solve(x, y, target):
    if target > x + y:
        return False
    g = gcd(x, y)
    return target % g == 0 if g else target == 0
