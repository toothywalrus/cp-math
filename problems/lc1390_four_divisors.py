"""LeetCode 1390, Four Divisors, from each value's factorization.

Lesson 9: d(x) and sigma(x) from the prime factorization of x."""
from problems._divisors import divisor_count, divisor_sum

LESSON = 9
TITLE = "LeetCode 1390. Four Divisors"
URL = "https://leetcode.com/problems/four-divisors/"


def solve(nums):
    return sum(divisor_sum(x) for x in nums if divisor_count(x) == 4)
