"""LeetCode 875, Koko Eating Bananas.

Lesson 2: at speed k a pile of p takes ceil_div(p, k) hours; binary search
for the smallest k whose total fits in h."""
from cpmath.division import ceil_div

LESSON = 2
TITLE = "LeetCode 875. Koko Eating Bananas"
URL = "https://leetcode.com/problems/koko-eating-bananas/"


def solve(piles, h):
    lo, hi = 1, max(piles)
    while lo < hi:
        k = (lo + hi) // 2
        if sum(ceil_div(p, k) for p in piles) <= h:
            hi = k
        else:
            lo = k + 1
    return lo
