"""LeetCode 507, Perfect Number.

Lesson 4: sum the divisors found in pairs up to sqrt(n)."""
from cpmath.trial_division import divisors

LESSON = 4
TITLE = "LeetCode 507. Perfect Number"
URL = "https://leetcode.com/problems/perfect-number/"


def solve(num):
    return num > 1 and sum(divisors(num)) == 2 * num
