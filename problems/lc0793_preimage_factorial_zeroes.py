"""LeetCode 793, Preimage Size of Factorial Zeroes Function.

Lesson 10: Z(x) = legendre(x, 5) is non-decreasing and constant on blocks
of five, so binary search for the first x with Z(x) >= k: if Z(x) == k
there are exactly 5 such x, else none."""
from problems._legendre import legendre

LESSON = 10
TITLE = "LeetCode 793. Preimage Size of Factorial Zeroes Function"
URL = "https://leetcode.com/problems/preimage-size-of-factorial-zeroes-function/"


def solve(k):
    lo, hi = 0, 5 * (k + 1)
    while lo < hi:
        mid = (lo + hi) // 2
        if legendre(mid, 5) >= k:
            hi = mid
        else:
            lo = mid + 1
    return 5 if legendre(lo, 5) == k else 0
