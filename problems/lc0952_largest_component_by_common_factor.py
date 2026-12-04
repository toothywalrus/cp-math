"""LeetCode 952, Largest Component Size by Common Factor.

Lesson 7: union each value with its distinct prime factors (from the spf
table) and count the values in the largest group."""
from collections import Counter

from cpmath.spf import distinct_primes_spf, spf_table
from problems._unionfind import DSU

LESSON = 7
TITLE = "LeetCode 952. Largest Component Size by Common Factor"
URL = "https://leetcode.com/problems/largest-component-size-by-common-factor/"


def solve(nums):
    m = max(nums)
    spf = spf_table(m)
    dsu = DSU(m + 1)
    for x in nums:
        for p in distinct_primes_spf(x, spf):
            dsu.union(x, p)
    return max(Counter(dsu.find(x) for x in nums).values())
