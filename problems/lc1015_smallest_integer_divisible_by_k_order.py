"""LeetCode 1015, Smallest Integer Divisible by K, by the order of 10.

Lesson 17: the number made of n ones is (10**n - 1) / 9, so k divides it
exactly when 9k divides 10**n - 1, that is when 10**n == 1 (mod 9k). For k
coprime to 10, 10 is coprime to 9k, and the smallest such n is the order of
10 mod 9k. If k is even or a multiple of 5 there is none: every such number
is odd and ends in 1. Lesson 11's solver (lc1015_smallest_integer_divisible_by_k)
follows the remainders one digit at a time instead.
"""
from cpmath.discrete_log import order
from cpmath.gcd import gcd

LESSON = 17
TITLE = "LeetCode 1015. Smallest Integer Divisible by K (order of 10)"
URL = "https://leetcode.com/problems/smallest-integer-divisible-by-k/"
DATA = "lc1015_smallest_integer_divisible_by_k"


def solve(k):
    if gcd(k, 10) != 1:
        return -1
    return order(10, 9 * k)
