"""LeetCode 2761, Prime Pairs With Target Sum.

Lesson 5: one sieve up to n, then x and n - x for each x <= n / 2."""
from cpmath.sieve import sieve_flags

LESSON = 5
TITLE = "LeetCode 2761. Prime Pairs With Target Sum"
URL = "https://leetcode.com/problems/prime-pairs-with-target-sum/"


def solve(n):
    flags = sieve_flags(n)
    return [[x, n - x] for x in range(2, n // 2 + 1) if flags[x] and flags[n - x]]
