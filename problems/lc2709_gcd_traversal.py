"""LeetCode 2709, Greatest Common Divisor Traversal.

Lesson 7: two indices are linked when their values share a prime, so
factor each value with the spf table and union the index with a node per
distinct prime. A 1 shares no prime with anything."""
from cpmath.spf import distinct_primes_spf, spf_table
from problems._unionfind import DSU

LESSON = 7
TITLE = "LeetCode 2709. Greatest Common Divisor Traversal"
URL = "https://leetcode.com/problems/greatest-common-divisor-traversal/"


def solve(nums):
    n = len(nums)
    if n == 1:
        return True
    if 1 in nums:
        return False
    m = max(nums)
    spf = spf_table(m)
    dsu = DSU(n + m + 1)                     # node n + p for the prime p
    for i, x in enumerate(nums):
        for p in distinct_primes_spf(x, spf):
            dsu.union(i, n + p)
    return len({dsu.find(i) for i in range(n)}) == 1
