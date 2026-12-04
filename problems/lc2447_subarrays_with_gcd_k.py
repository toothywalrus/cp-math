"""LeetCode 2447, Number of Subarrays With GCD Equal to K.

Lesson 3: the subarrays ending at each index have only a few distinct gcds,
kept as runs; count_subarrays_with_gcd adds up the runs whose gcd is k."""
from cpmath.gcd_arrays import count_subarrays_with_gcd

LESSON = 3
TITLE = "LeetCode 2447. Number of Subarrays With GCD Equal to K"
URL = "https://leetcode.com/problems/number-of-subarrays-with-gcd-equal-to-k/"


def solve(nums, k):
    return count_subarrays_with_gcd(nums, k)
