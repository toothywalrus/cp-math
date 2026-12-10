"""LeetCode 1015, Smallest Integer Divisible by K.

Lesson 11: the number 11...1 with n ones is too large to build, but its
residue follows from the previous one, r -> (10 r + 1) % k. There are only k
residues, and each one fixes the next, so if none of the first k is 0 they
have started repeating without 0 and never reach it: the answer is -1."""

LESSON = 11
TITLE = "LeetCode 1015. Smallest Integer Divisible by K"
URL = "https://leetcode.com/problems/smallest-integer-divisible-by-k/"


def solve(k):
    r = 0
    for length in range(1, k + 1):
        r = (r * 10 + 1) % k
        if r == 0:
            return length
    return -1
