"""LeetCode 2507, Smallest Value After Replacing With Sum of Prime Factors.

Lesson 4: replace n by the sum of p * e over factorize(n) until it stops
changing (it does at a prime, and at 4 = 2 + 2)."""
from cpmath.trial_division import factorize

LESSON = 4
TITLE = "LeetCode 2507. Smallest Value After Replacing With Sum of Prime Factors"
URL = "https://leetcode.com/problems/smallest-value-after-replacing-with-sum-of-prime-factors/"


def solve(n):
    while True:
        s = sum(p * e for p, e in factorize(n))
        if s == n:
            return n
        n = s
