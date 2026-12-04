"""LeetCode 172, Factorial Trailing Zeroes.

Lesson 10: the zeros are min(e_2, e_5) = e_5, the exponent of 5 in n!."""
from problems._legendre import legendre

LESSON = 10
TITLE = "LeetCode 172. Factorial Trailing Zeroes"
URL = "https://leetcode.com/problems/factorial-trailing-zeroes/"


def solve(n):
    return legendre(n, 5)
