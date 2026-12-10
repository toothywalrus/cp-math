"""LeetCode 1497, Check If Array Pairs Are Divisible by k.

Lesson 11: a + b is divisible by k exactly when b % k == (k - a % k) % k, so
the pairing exists exactly when each residue r has as many values as its
partner k - r, and the self-paired residues (0, and k/2 for even k) have an
even count. The values can be negative; Python's % gives each one its
residue in [0, k)."""
from collections import Counter

LESSON = 11
TITLE = "LeetCode 1497. Check If Array Pairs Are Divisible by k"
URL = "https://leetcode.com/problems/check-if-array-pairs-are-divisible-by-k/"


def solve(arr, k):
    count = Counter(x % k for x in arr)
    for r in range(k):
        partner = (k - r) % k
        if r == partner:
            if count[r] % 2:
                return False
        elif count[r] != count[partner]:
            return False
    return True
