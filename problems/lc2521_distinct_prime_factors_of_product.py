"""LeetCode 2521, Distinct Prime Factors of Product of Array.

Lesson 4: the product's primes are the union of the elements' primes, so
factorize each element and collect the primes in a set."""
from cpmath.trial_division import factorize

LESSON = 4
TITLE = "LeetCode 2521. Distinct Prime Factors of Product of Array"
URL = "https://leetcode.com/problems/distinct-prime-factors-of-product-of-array/"


def solve(nums):
    return len({p for x in nums for p, _ in factorize(x)})
