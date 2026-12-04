"""LeetCode 1250, Check If It Is a Good Array.

Lesson 1 (Bezout for many numbers): integer combinations of the elements
reach exactly the multiples of their gcd, so 1 is reachable iff the gcd
of all of them is 1."""
from functools import reduce

from cpmath.gcd import gcd

LESSON = 1
TITLE = "LeetCode 1250. Check If It Is a Good Array"
URL = "https://leetcode.com/problems/check-if-it-is-a-good-array/"


def solve(nums):
    return reduce(gcd, nums, 0) == 1
