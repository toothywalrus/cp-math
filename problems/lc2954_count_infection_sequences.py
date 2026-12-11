"""LeetCode 2954, Count the Number of Infection Sequences.

Lesson 18: the healthy positions form runs between the infected ones, and
each run is infected from its ends inward, independently of the others. A
run that touches the end of the line can only be infected from one side: one
order. A run of length L between two infected positions: each step takes its
left or its right end, a free choice for all but the last, 2**(L - 1)
orders. The runs' orders interleave in (total)! / (L1! L2! ...) ways, a
multinomial coefficient from the factorial tables, mod 10**9 + 7.
"""
from cpmath.binomial import Binomials
from cpmath.power import pow_mod

LESSON = 18
TITLE = "LeetCode 2954. Count the Number of Infection Sequences"
URL = "https://leetcode.com/problems/count-the-number-of-infection-sequences/"

MOD = 10 ** 9 + 7


def solve(n, sick):
    B = Binomials(n, MOD)
    runs = [sick[0]] + [b - a - 1 for a, b in zip(sick, sick[1:])] + [n - 1 - sick[-1]]
    ans = B.multinomial(runs)
    for L in runs[1:-1]:                        # runs with infected neighbours on both sides
        if L > 0:
            ans = ans * pow_mod(2, L - 1, MOD) % MOD
    return ans
