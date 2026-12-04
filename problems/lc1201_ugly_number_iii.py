"""LeetCode 1201, Ugly Number III.

Lesson 2: the numbers up to x divisible by a, b or c number, by
inclusion-exclusion, a sum of floors x // lcm(...); binary search on x."""
from cpmath.gcd import lcm

LESSON = 2
TITLE = "LeetCode 1201. Ugly Number III"
URL = "https://leetcode.com/problems/ugly-number-iii/"


def solve(n, a, b, c):
    ab, bc, ca = lcm(a, b), lcm(b, c), lcm(c, a)
    abc = lcm(ab, c)

    def count(x):
        return x // a + x // b + x // c - x // ab - x // bc - x // ca + x // abc

    lo, hi = 1, n * min(a, b, c)
    while lo < hi:
        mid = (lo + hi) // 2
        if count(mid) >= n:
            hi = mid
        else:
            lo = mid + 1
    return lo
