"""LeetCode 1998, GCD Sort of an Array.

Lesson 7: values sharing a prime can swap, and swaps compose, so union
each value with its prime factors from the spf table; the sort works
exactly when each value and the value at its place in the sorted array
are in the same group."""
from cpmath.spf import distinct_primes_spf, spf_table
from problems._unionfind import DSU

LESSON = 7
TITLE = "LeetCode 1998. GCD Sort of an Array"
URL = "https://leetcode.com/problems/gcd-sort-of-an-array/"


def solve(nums):
    m = max(nums)
    spf = spf_table(m)
    dsu = DSU(m + 1)
    for x in nums:
        for p in distinct_primes_spf(x, spf):
            dsu.union(x, p)
    return all(dsu.find(a) == dsu.find(b) for a, b in zip(nums, sorted(nums)))
