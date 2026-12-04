"""LeetCode 878, Nth Magical Number.

Lesson 1: up to x there are x//a + x//b - x//lcm(a, b) numbers divisible
by a or b; binary search for the smallest x with n of them."""
from cpmath.gcd import lcm

LESSON = 1
TITLE = "LeetCode 878. Nth Magical Number"
URL = "https://leetcode.com/problems/nth-magical-number/"


def solve(n, a, b):
    l = lcm(a, b)
    lo, hi = 1, n * min(a, b)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid // a + mid // b - mid // l >= n:
            hi = mid
        else:
            lo = mid + 1
    return lo % (10**9 + 7)
