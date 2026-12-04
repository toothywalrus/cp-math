"""LeetCode 263, Ugly Number.

Lesson 4: trial division by 2, 3 and 5 only, dividing each out completely;
n is ugly when 1 is left."""
LESSON = 4
TITLE = "LeetCode 263. Ugly Number"
URL = "https://leetcode.com/problems/ugly-number/"


def solve(n):
    if n <= 0:
        return False
    for p in (2, 3, 5):
        while n % p == 0:
            n //= p
    return n == 1
