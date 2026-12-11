"""LeetCode 2221, Find Triangular Sum of an Array.

Lesson 19: each round replaces neighbours by their sum mod 10, so after
n - 1 rounds the single value is sum of C(n-1, i) * nums[i], mod 10. The
modulus 10 is composite (2! has no inverse), so the binomial row comes from
Pascal's rule, pascal_row(n - 1, 10).
"""
from cpmath.pascal import pascal_row

LESSON = 19
TITLE = "LeetCode 2221. Find Triangular Sum of an Array"
URL = "https://leetcode.com/problems/find-triangular-sum-of-an-array/"


def solve(nums):
    row = pascal_row(len(nums) - 1, 10)
    return sum(c * x for c, x in zip(row, nums)) % 10
