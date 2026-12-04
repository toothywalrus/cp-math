"""LeetCode 1952, Three Divisors.

Lesson 9: d(n) = prod (e + 1) is 3 only for the square of a prime."""
from problems._divisors import divisor_count

LESSON = 9
TITLE = "LeetCode 1952. Three Divisors"
URL = "https://leetcode.com/problems/three-divisors/"


def solve(n):
    return divisor_count(n) == 3
