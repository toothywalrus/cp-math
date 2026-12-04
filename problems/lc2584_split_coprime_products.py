"""LeetCode 2584, Split the Array to Make Coprime Products.

Lesson 7: factor each value with the spf table and record each prime's
last index; scanning from the left, the first i <= n - 2 where every prime
seen so far ends by i is the answer."""
from cpmath.spf import distinct_primes_spf, spf_table

LESSON = 7
TITLE = "LeetCode 2584. Split the Array to Make Coprime Products"
URL = "https://leetcode.com/problems/split-the-array-to-make-coprime-products/"


def solve(nums):
    spf = spf_table(max(nums))
    primes = [distinct_primes_spf(x, spf) for x in nums]
    last = {}
    for i, ps in enumerate(primes):
        for p in ps:
            last[p] = i
    reach = 0
    for i in range(len(nums) - 1):
        for p in primes[i]:
            reach = max(reach, last[p])
        if reach == i:
            return i
    return -1
