"""LeetCode 3405, Count the Number of Arrays with K Matching Adjacent Elements.

Lesson 13: choose which k of the n - 1 adjacent pairs are equal, C(n-1, k);
the first element has m choices and each of the other n - 1 - k pairs m - 1.
The binomial is (n-1)! / (k! (n-1-k)!), divided mod 10**9 + 7 with inverse
factorials."""
from cpmath.power import pow_mod
from problems._factorials import factorial_tables

LESSON = 13
TITLE = "LeetCode 3405. Count the Number of Arrays with K Matching Adjacent Elements"
URL = "https://leetcode.com/problems/count-the-number-of-arrays-with-k-matching-adjacent-elements/"

MOD = 10 ** 9 + 7


def solve(n, m, k):
    fact, inv_fact = factorial_tables(n, MOD)
    choose = fact[n - 1] * inv_fact[k] % MOD * inv_fact[n - 1 - k] % MOD
    return choose * m % MOD * pow_mod(m - 1, n - 1 - k, MOD) % MOD
