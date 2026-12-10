"""LeetCode 2514, Count Anagrams.

Lesson 13: each word contributes the number of distinct orderings of its
letters, len! / (c1! c2! ...), and the words multiply. Mod 10**9 + 7 the
division is a multiplication by inverse factorials."""
from collections import Counter

from problems._factorials import factorial_tables

LESSON = 13
TITLE = "LeetCode 2514. Count Anagrams"
URL = "https://leetcode.com/problems/count-anagrams/"

MOD = 10 ** 9 + 7


def solve(s):
    words = s.split(" ")
    fact, inv_fact = factorial_tables(max(map(len, words)), MOD)
    ans = 1
    for w in words:
        ans = ans * fact[len(w)] % MOD
        for c in Counter(w).values():
            ans = ans * inv_fact[c] % MOD
    return ans
