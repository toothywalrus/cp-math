"""LeetCode 1916, Count Ways to Build Rooms in an Ant Colony.

Lesson 18: a room can be built once its parent is, so a valid order of a
subtree is its root followed by an interleaving of its children's subtrees'
orders. Interleaving subtrees of sizes s1, s2, ... gives a multinomial
coefficient, and multiplying these out over the tree leaves n! divided by
the product of all subtree sizes (each size appears once as the factorial
of a whole subtree, against (size - 1)! of the subtree without its root).
The divisions are multiplications by inverses read from the factorial
tables, mod 10**9 + 7.
"""
from cpmath.binomial import Binomials

LESSON = 18
TITLE = "LeetCode 1916. Count Ways to Build Rooms in an Ant Colony"
URL = "https://leetcode.com/problems/count-ways-to-build-rooms-in-an-ant-colony/"

MOD = 10 ** 9 + 7


def solve(prevRoom):
    n = len(prevRoom)
    children = [[] for _ in range(n)]
    for v in range(1, n):
        children[prevRoom[v]].append(v)
    order, stack = [], [0]                      # parents before children
    while stack:
        v = stack.pop()
        order.append(v)
        stack.extend(children[v])
    size = [1] * n
    for v in reversed(order):
        if v:
            size[prevRoom[v]] += size[v]
    B = Binomials(n, MOD)
    ans = B.fact[n]
    for s in size:
        ans = ans * B.inverse(s) % MOD
    return ans
