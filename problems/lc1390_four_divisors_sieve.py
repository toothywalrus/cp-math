"""LeetCode 1390, Four Divisors, with lesson 6's sieves.

Lesson 6: d and sigma are multiplicative, so a linear sieve up to max(nums)
(one run for each) gives both for every value; add sigma(x) for each x with d(x) = 4."""
from cpmath.linear_sieve import divisor_counts, divisor_sums

LESSON = 6
TITLE = "LeetCode 1390. Four Divisors"
URL = "https://leetcode.com/problems/four-divisors/"
DATA = "lc1390_four_divisors"


def solve(nums):
    n = max(nums)
    d, sigma = divisor_counts(n), divisor_sums(n)
    return sum(sigma[x] for x in nums if d[x] == 4)
