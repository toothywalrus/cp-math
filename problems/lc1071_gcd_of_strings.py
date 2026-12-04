"""LeetCode 1071, Greatest Common Divisor of Strings.

Lesson 1: if some string divides both, s + t == t + s, and then the longest
divisor has length gcd(len(s), len(t))."""
from cpmath.gcd import gcd

LESSON = 1
TITLE = "LeetCode 1071. Greatest Common Divisor of Strings"
URL = "https://leetcode.com/problems/greatest-common-divisor-of-strings/"


def solve(str1, str2):
    if str1 + str2 != str2 + str1:
        return ""
    return str1[:gcd(len(str1), len(str2))]
