"""LeetCode 1492, The kth Factor of n.

Lesson 4: divisors() lists them in increasing order from the pairs
(d, n // d) with d <= sqrt(n)."""
from cpmath.trial_division import divisors

LESSON = 4
TITLE = "LeetCode 1492. The kth Factor of n"
URL = "https://leetcode.com/problems/the-kth-factor-of-n/"


def solve(n, k):
    ds = divisors(n)
    return ds[k - 1] if k <= len(ds) else -1
