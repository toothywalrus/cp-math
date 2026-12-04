"""LeetCode 2614, Prime In Diagonal.

Lesson 4: is_prime on each value of the two diagonals."""
from cpmath.trial_division import is_prime

LESSON = 4
TITLE = "LeetCode 2614. Prime In Diagonal"
URL = "https://leetcode.com/problems/prime-in-diagonal/"


def solve(nums):
    n = len(nums)
    values = {nums[i][i] for i in range(n)} | {nums[i][n - 1 - i] for i in range(n)}
    return max((v for v in values if is_prime(v)), default=0)
