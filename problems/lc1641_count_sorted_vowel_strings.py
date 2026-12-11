"""LeetCode 1641, Count Sorted Vowel Strings.

Lesson 19: a sorted string of length n over the 5 vowels is fixed by how
many times each vowel occurs, a solution of x1 + ... + x5 = n in
non-negative integers: stars and bars, C(n + 4, 4).
"""
from cpmath.pascal import stars_and_bars

LESSON = 19
TITLE = "LeetCode 1641. Count Sorted Vowel Strings"
URL = "https://leetcode.com/problems/count-sorted-vowel-strings/"


def solve(n):
    return stars_and_bars(n, 5)
