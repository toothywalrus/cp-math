"""LeetCode 2523, Closest Prime Numbers in Range.

Lesson 5: sieve up to right, then compare neighbouring primes in the range;
the first pair wins a tie."""
from itertools import pairwise

from cpmath.sieve import primes_up_to

LESSON = 5
TITLE = "LeetCode 2523. Closest Prime Numbers in Range"
URL = "https://leetcode.com/problems/closest-prime-numbers-in-range/"


def solve(left, right):
    ps = [p for p in primes_up_to(right) if p >= left]
    best = [-1, -1]
    for a, b in pairwise(ps):
        if best[0] == -1 or b - a < best[1] - best[0]:
            best = [a, b]
    return best
