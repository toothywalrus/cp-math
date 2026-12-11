"""LeetCode 2400, Number of Ways to Reach a Position After Exactly k Steps.

Lesson 18: with r steps right and k - r steps left, the walk ends
r - (k - r) = 2r - k from the start, so 2r - k must be the signed distance
d = endPos - startPos. That fixes r = (k + d) / 2, which must be an integer
in [0, k]; the answer is C(k, r) mod 10**9 + 7, from the factorial tables.
"""
from cpmath.binomial import Binomials

LESSON = 18
TITLE = "LeetCode 2400. Number of Ways to Reach a Position After Exactly k Steps"
URL = "https://leetcode.com/problems/number-of-ways-to-reach-a-position-after-exactly-k-steps/"

MOD = 10 ** 9 + 7


def solve(startPos, endPos, k):
    d = endPos - startPos
    if abs(d) > k or (k + d) % 2:
        return 0
    return Binomials(k, MOD).C(k, (k + d) // 2)
