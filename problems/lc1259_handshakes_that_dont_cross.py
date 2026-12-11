"""LeetCode 1259, Handshakes That Don't Cross.

Lesson 19: person 1 shakes hands with someone, and for no handshake to cross
that one, the people on each side of it must pair up among themselves: an
even number 2j on one side and 2(m - 1 - j) on the other, for m = n / 2
pairs in all. That is the Catalan recurrence, so the count is C_m, here mod
10**9 + 7 from lesson 18's tables (2m < the prime).
"""
from cpmath.pascal import catalan_mod_prime

LESSON = 19
TITLE = "LeetCode 1259. Handshakes That Don't Cross"
URL = "https://leetcode.com/problems/handshakes-that-dont-cross/"

MOD = 10 ** 9 + 7


def solve(numPeople):
    return catalan_mod_prime(numPeople // 2, MOD)
