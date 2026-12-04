"""LeetCode 2818, Apply Operations to Maximize Score.

Lesson 6: the prime score is omega, from omega_sieve up to max(nums). The
rest: element i is the one chosen in the subarrays that have no larger
score on its right and no score at least as large on its left (monotonic
stacks), and the largest values are used first."""
from cpmath.linear_sieve import omega_sieve

LESSON = 6
TITLE = "LeetCode 2818. Apply Operations to Maximize Score"
URL = "https://leetcode.com/problems/apply-operations-to-maximize-score/"
MOD = 10**9 + 7


def solve(nums, k):
    omega = omega_sieve(max(nums))
    s = [omega[x] for x in nums]
    n = len(nums)
    left, right = [-1] * n, [n] * n
    stack = []
    for i in range(n):                       # last j < i with s[j] >= s[i]
        while stack and s[stack[-1]] < s[i]:
            right[stack.pop()] = i           # first j > i with s[j] > s[i]
        left[i] = stack[-1] if stack else -1
        stack.append(i)
    score = 1
    for i in sorted(range(n), key=lambda i: -nums[i]):
        if k == 0:
            break
        uses = min(k, (i - left[i]) * (right[i] - i))
        score = score * pow(nums[i], uses, MOD) % MOD
        k -= uses
    return score
