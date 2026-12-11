"""LeetCode 1569, Number of Ways to Reorder Array to Get Same BST.

Lesson 18: an order gives the same tree exactly when its first element is
the root and its restrictions to the smaller and to the larger keys give the
same left and right subtrees. Those two orders can be interleaved in
C(l + r, l) ways for subtrees of l and r keys, so the count is a product of
binomial coefficients over the tree, computed bottom-up; the answer leaves
out the given order itself (minus 1), mod 10**9 + 7.
"""
from cpmath.binomial import Binomials

LESSON = 18
TITLE = "LeetCode 1569. Number of Ways to Reorder Array to Get Same BST"
URL = "https://leetcode.com/problems/number-of-ways-to-reorder-array-to-get-same-bst/"

MOD = 10 ** 9 + 7


def solve(nums):
    B = Binomials(len(nums), MOD)
    # (orders of this list that build the same tree), without recursion:
    # each stack entry is a list still to be split, results come back in pairs
    results = {}
    stack = [(tuple(nums), False)]
    while stack:
        seq, ready = stack.pop()
        if len(seq) <= 2:
            results[seq] = 1
            continue
        left = tuple(x for x in seq if x < seq[0])
        right = tuple(x for x in seq if x > seq[0])
        if ready:
            results[seq] = (B.C(len(left) + len(right), len(left))
                            * results[left] % MOD * results[right] % MOD)
        else:
            stack.append((seq, True))
            stack.append((left, False))
            stack.append((right, False))
    return (results[tuple(nums)] - 1) % MOD
