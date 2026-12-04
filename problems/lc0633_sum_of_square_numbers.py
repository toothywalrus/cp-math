"""LeetCode 633, Sum of Square Numbers.

Lesson 2: for each a with a*a <= c, test whether c - a*a is a perfect
square with is_square (isqrt underneath, no floats)."""
from cpmath.division import is_square, isqrt

LESSON = 2
TITLE = "LeetCode 633. Sum of Square Numbers"
URL = "https://leetcode.com/problems/sum-of-square-numbers/"


def solve(c):
    return any(is_square(c - a * a) for a in range(isqrt(c) + 1))
