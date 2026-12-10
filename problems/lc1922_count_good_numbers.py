"""LeetCode 1922, Count Good Numbers.

Lesson 12: the even positions have 5 choices and the odd ones 4, so the
count is 5**ceil(n/2) * 4**floor(n/2) mod 10**9 + 7, two fast powers with
exponents up to about 5 * 10**14."""
from cpmath.power import pow_mod

LESSON = 12
TITLE = "LeetCode 1922. Count Good Numbers"
URL = "https://leetcode.com/problems/count-good-numbers/"

MOD = 10 ** 9 + 7


def solve(n):
    return pow_mod(5, (n + 1) // 2, MOD) * pow_mod(4, n // 2, MOD) % MOD
