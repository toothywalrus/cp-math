"""LeetCode 507, Perfect Number, by the divisor-sum formula.

Lesson 9: n is perfect when sigma(n) = 2n, with sigma from the
factorization."""
from problems._divisors import divisor_sum

LESSON = 9
TITLE = "LeetCode 507. Perfect Number"
URL = "https://leetcode.com/problems/perfect-number/"
DATA = "lc0507_perfect_number"


def solve(num):
    return num > 1 and divisor_sum(num) == 2 * num
