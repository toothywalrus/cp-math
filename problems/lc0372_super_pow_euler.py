"""LeetCode 372, Super Pow, by Euler's theorem.

Lesson 14. 1337 = 7 * 191, so phi(1337) = 6 * 190 = 1140. Reduce the exponent
(a list of decimal digits) mod 1140 by Horner's rule, and add 1140 back when
the exponent is at least 1140: that keeps the answer right for a base that
shares the factor 7 or 191 with 1337. Lesson 12 listed the same problem
solved digit by digit instead, without reducing the exponent.
"""
from cpmath.modular import decimal_mod
from cpmath.power import pow_mod
from cpmath.totient import phi

LESSON = 14
TITLE = "LeetCode 372. Super Pow (exponent mod phi(1337))"
URL = "https://leetcode.com/problems/super-pow/"
DATA = "lc0372_super_pow"

M = 1337
PHI = phi(M)                                    # 1140


def solve(a, b):
    digits = "".join(map(str, b))
    r = decimal_mod(digits, PHI)
    big = len(digits) > len(str(PHI)) or int(digits) >= PHI
    return pow_mod(a, r + PHI if big else r, M)
