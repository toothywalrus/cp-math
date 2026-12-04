"""LeetCode 2654, Minimum Number of Operations to Make All Array Elements
Equal to 1.

Lesson 3: with ones already present, each other element takes one step.
Otherwise the first 1 costs (L - 1) steps for the shortest subarray of
length L with gcd 1, and then each of the other n - 1 elements one more."""
from cpmath.gcd_arrays import shortest_subarray_with_gcd_1

LESSON = 3
TITLE = "LeetCode 2654. Minimum Number of Operations to Make All Array Elements Equal to 1"
URL = "https://leetcode.com/problems/minimum-number-of-operations-to-make-all-array-elements-equal-to-1/"


def solve(nums):
    n, ones = len(nums), nums.count(1)
    if ones:
        return n - ones
    length = shortest_subarray_with_gcd_1(nums)
    return -1 if length is None else (length - 1) + (n - 1)
