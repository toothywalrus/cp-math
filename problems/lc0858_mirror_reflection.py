"""LeetCode 858, Mirror Reflection.

Lesson 15. Unfold the reflections: the ray rises q for every width p it
crosses, and it meets a corner after the first k >= 1 widths with
k q == 0 (mod p). The solutions of that congruence are the multiples of
p / gcd(p, q) (solve_congruence gives the class 0 with that step), so
k = p / g, and the ray has then risen k q / p = q / g room heights. The
parities of k and q / g say which corner it is: k even is the left wall's
corner (receptor 2); otherwise an even number of heights is the bottom
(receptor 0), an odd one the top (receptor 1).
"""
from cpmath.congruence import solve_congruence

LESSON = 15
TITLE = "LeetCode 858. Mirror Reflection"
URL = "https://leetcode.com/problems/mirror-reflection/"


def solve(p, q):
    _, k = solve_congruence(q, 0, p)             # smallest k >= 1 with k q == 0 (mod p)
    heights = k * q // p
    if k % 2 == 0:
        return 2
    return 0 if heights % 2 == 0 else 1
