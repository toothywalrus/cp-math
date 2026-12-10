"""LeetCode 1969, Minimum Non-Zero Product of the Array Elements.

Lesson 12: the smallest product is (2**p - 1) * (2**p - 2)**(2**(p-1) - 1);
the base is reduced mod 10**9 + 7 first, the exponent (up to 2**59) is not,
and square-and-multiply takes about 60 steps."""
from cpmath.power import pow_mod

LESSON = 12
TITLE = "LeetCode 1969. Minimum Non-Zero Product of the Array Elements"
URL = "https://leetcode.com/problems/minimum-non-zero-product-of-the-array-elements/"

MOD = 10 ** 9 + 7


def solve(p):
    top = 2 ** p - 1
    return top % MOD * pow_mod(top - 1, 2 ** (p - 1) - 1, MOD) % MOD
