"""LeetCode 2427, Number of Common Factors.

Lesson 9: the common divisors of a and b are the divisors of gcd(a, b), so
the answer is d(gcd(a, b))."""
from cpmath.gcd import gcd
from problems._divisors import divisor_count

LESSON = 9
TITLE = "LeetCode 2427. Number of Common Factors"
URL = "https://leetcode.com/problems/number-of-common-factors/"


def solve(a, b):
    return divisor_count(gcd(a, b))
