"""LeetCode 1175, Prime Arrangements.

Lesson 5: with k = pi(n) from the sieve, the primes fill the k prime
places in k! ways and the rest in (n - k)! ways."""
from math import factorial

from cpmath.sieve import count_primes

LESSON = 5
TITLE = "LeetCode 1175. Prime Arrangements"
URL = "https://leetcode.com/problems/prime-arrangements/"


def solve(n):
    k = count_primes(n)
    return factorial(k) * factorial(n - k) % (10**9 + 7)
