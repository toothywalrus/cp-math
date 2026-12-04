"""LeetCode 204, Count Primes.

Lesson 5: the primes strictly below n are count_primes(n - 1)."""
from cpmath.sieve import count_primes

LESSON = 5
TITLE = "LeetCode 204. Count Primes"
URL = "https://leetcode.com/problems/count-primes/"


def solve(n):
    return count_primes(n - 1) if n > 2 else 0
