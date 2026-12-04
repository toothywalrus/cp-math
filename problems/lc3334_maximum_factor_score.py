"""LeetCode 3334, Find the Maximum Factor Score of Array.

Lesson 3: prefix and suffix gcds (and the same for lcms) give the gcd and
lcm without each element in linear time; also try removing nothing."""
from cpmath.gcd import lcm
from cpmath.gcd_arrays import gcd_without_each, prefix_gcds


def _lcm(a, b):
    """lcm, with 0 standing for "no elements" (as the gcd's 0 does)."""
    return a or b if 0 in (a, b) else lcm(a, b)


LESSON = 3
TITLE = "LeetCode 3334. Find the Maximum Factor Score of Array"
URL = "https://leetcode.com/problems/find-the-maximum-factor-score-of-array/"


def solve(nums):
    n = len(nums)
    pre_l, suf_l = [0], [0] * (n + 1)
    for x in nums:
        pre_l.append(_lcm(pre_l[-1], x))
    for i in range(n - 1, -1, -1):
        suf_l[i] = _lcm(suf_l[i + 1], nums[i])
    best = prefix_gcds(nums)[n] * pre_l[n]
    for i, g in enumerate(gcd_without_each(nums)):
        best = max(best, g * _lcm(pre_l[i], suf_l[i + 1]))
    return best
