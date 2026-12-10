"""LeetCode 372, Super Pow.

Lesson 12: the exponent comes as a list of decimal digits; a**(10 q + d) =
(a**q)**10 * a**d, one digit at a time, so the exponent is never built and
never reduced (reducing it mod 1337 would be wrong)."""
from cpmath.power import pow_mod_digits

LESSON = 12
TITLE = "LeetCode 372. Super Pow"
URL = "https://leetcode.com/problems/super-pow/"


def solve(a, b):
    return pow_mod_digits(a, "".join(map(str, b)), 1337)
