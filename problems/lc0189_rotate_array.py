"""LeetCode 189, Rotate Array (returns the rotated list).

Lesson 15. Rotating right by k sends index i to (i + k) mod n. Following that
map from i comes back to i after n / gcd(n, k) moves, since k t == 0 (mod n)
has its smallest positive solution t = n / gcd(n, k); so the indices fall into
gcd(n, k) cycles (step_cycles), and each cycle is rotated in place with one
spare value, n moves in all.
"""
from cpmath.congruence import step_cycles

LESSON = 15
TITLE = "LeetCode 189. Rotate Array"
URL = "https://leetcode.com/problems/rotate-array/"


def solve(nums, k):
    n = len(nums)
    k %= n
    for cycle in step_cycles(k, n):              # cycle[j + 1] = (cycle[j] + k) % n
        carry = nums[cycle[-1]]
        for i in cycle:
            nums[i], carry = carry, nums[i]
    return nums
