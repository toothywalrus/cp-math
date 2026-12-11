"""LeetCode 1735, Count Ways to Make Array With Product.

Lesson 19: an array of n positive integers with product k is fixed by how
each prime power q**e of k is split among the n entries, and the primes are
independent. Splitting e factors q among n entries is a solution of
x1 + ... + xn = e: stars and bars, C(e + n - 1, n - 1). The binomials come
from lesson 18's tables mod 10**9 + 7 (e + n - 1 is far below the prime).
"""
from cpmath.binomial import Binomials
from cpmath.trial_division import factorize

LESSON = 19
TITLE = "LeetCode 1735. Count Ways to Make Array With Product"
URL = "https://leetcode.com/problems/count-ways-to-make-array-with-product/"

MOD = 10 ** 9 + 7


def solve(queries):
    top = max(n + max(k.bit_length(), 1) for n, k in queries)   # e <= log2 k
    B = Binomials(top, MOD)
    out = []
    for n, k in queries:
        ways = 1
        for _, e in factorize(k):
            ways = ways * B.C(e + n - 1, n - 1) % MOD
        out.append(ways)
    return out
