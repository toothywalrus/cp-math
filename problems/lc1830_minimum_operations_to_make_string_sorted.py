"""LeetCode 1830, Minimum Number of Operations to Make String Sorted.

Lesson 13: the operation steps the string to the previous permutation of its
letters, so the answer is the number of distinct permutations smaller than
s. Going from the right, the permutations of the suffix s[i:] that start
with a smaller letter x number (L - 1)! * cnt[x] / (product of cnt!), with L
the suffix length; mod 10**9 + 7 the division uses inverse factorials."""
from problems._factorials import factorial_tables

LESSON = 13
TITLE = "LeetCode 1830. Minimum Number of Operations to Make String Sorted"
URL = "https://leetcode.com/problems/minimum-number-of-operations-to-make-string-sorted/"

MOD = 10 ** 9 + 7


def solve(s):
    n = len(s)
    fact, inv_fact = factorial_tables(n, MOD)
    cnt = [0] * 26
    ans = 0
    for i in range(n - 1, -1, -1):
        c = ord(s[i]) - 97
        cnt[c] += 1
        smaller = sum(cnt[:c])
        if smaller:
            ways = fact[n - i - 1] * smaller % MOD
            for k in cnt:
                ways = ways * inv_fact[k] % MOD
            ans = (ans + ways) % MOD
    return ans
