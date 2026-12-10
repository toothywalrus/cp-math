"""LeetCode 1680, Concatenation of Consecutive Binary Numbers.

Lesson 11: appending i in binary is r * 2**bits(i) + i, made of products and
sums only, so the running value can be reduced mod 10**9 + 7 after every
step and never grows past about 2**47."""

LESSON = 11
TITLE = "LeetCode 1680. Concatenation of Consecutive Binary Numbers"
URL = "https://leetcode.com/problems/concatenation-of-consecutive-binary-numbers/"

MOD = 10 ** 9 + 7


def solve(n):
    r = 0
    for i in range(1, n + 1):
        r = ((r << i.bit_length()) + i) % MOD
    return r
