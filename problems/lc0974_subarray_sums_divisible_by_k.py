"""LeetCode 974, Subarray Sums Divisible by K.

Lesson 11: a subarray's sum is a difference of two prefix sums, so it is
divisible by k exactly when the two prefix sums are congruent mod k; count
the pairs in each residue class. The values can be negative, and Python's %
still puts each prefix sum's residue in [0, k)."""
from cpmath.modular import count_subarrays_divisible

LESSON = 11
TITLE = "LeetCode 974. Subarray Sums Divisible by K"
URL = "https://leetcode.com/problems/subarray-sums-divisible-by-k/"


def solve(nums, k):
    return count_subarrays_divisible(nums, k)
