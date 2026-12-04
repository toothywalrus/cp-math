"""LeetCode 1979, Find Greatest Common Divisor of Array.

Lesson 1: one gcd, of the smallest and the largest element."""
from cpmath.gcd import gcd

LESSON = 1
TITLE = "LeetCode 1979. Find Greatest Common Divisor of Array"
URL = "https://leetcode.com/problems/find-greatest-common-divisor-of-array/"


def solve(nums):
    return gcd(min(nums), max(nums))
