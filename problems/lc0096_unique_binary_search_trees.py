"""LeetCode 96, Unique Binary Search Trees.

Lesson 19: the root j + 1 leaves j smaller keys for the left subtree and
n - 1 - j larger ones for the right, so the counts satisfy the Catalan
recurrence from the same start: the answer is the Catalan number C_n.
"""
from cpmath.pascal import catalan

LESSON = 19
TITLE = "LeetCode 96. Unique Binary Search Trees"
URL = "https://leetcode.com/problems/unique-binary-search-trees/"


def solve(n):
    return catalan(n)
