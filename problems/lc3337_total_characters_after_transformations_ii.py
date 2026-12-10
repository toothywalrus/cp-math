"""LeetCode 3337, Total Characters in String After Transformations II.

Lesson 12: one transformation maps the vector of letter counts by a fixed
26 x 26 matrix T (letter c feeds the nums[c] letters after it, cyclically),
so t transformations are T**t, about 2 log2 t matrix products."""
from cpmath.power import mat_mul, mat_pow

LESSON = 12
TITLE = "LeetCode 3337. Total Characters in String After Transformations II"
URL = "https://leetcode.com/problems/total-characters-in-string-after-transformations-ii/"

MOD = 10 ** 9 + 7


def solve(s, t, nums):
    T = [[0] * 26 for _ in range(26)]
    for c in range(26):
        for j in range(1, nums[c] + 1):
            T[(c + j) % 26][c] += 1
    counts = [[0] for _ in range(26)]
    for ch in s:
        counts[ord(ch) - 97][0] += 1
    after = mat_mul(mat_pow(T, t, MOD), counts, MOD)
    return sum(row[0] for row in after) % MOD
