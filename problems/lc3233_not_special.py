"""LeetCode 3233, Find the Count of Numbers Which Are Not Special.

Lesson 5: a number with exactly two proper divisors is the square of a
prime, so sieve up to sqrt(r) and subtract the primes p with
l <= p^2 <= r."""
from cpmath.division import isqrt
from cpmath.sieve import primes_up_to

LESSON = 5
TITLE = "LeetCode 3233. Find the Count of Numbers Which Are Not Special"
URL = "https://leetcode.com/problems/find-the-count-of-numbers-which-are-not-special/"


def solve(l, r):
    special = sum(1 for p in primes_up_to(isqrt(r)) if p * p >= l)
    return r - l + 1 - special
