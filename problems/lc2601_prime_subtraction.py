"""LeetCode 2601, Prime Subtraction Operation.

Lesson 5: the primes below 1000 from the sieve; left to right, subtract the
largest prime below nums[i] - prev when there is one, and fail when the
value does not stay above the previous one."""
from bisect import bisect_left

from cpmath.sieve import primes_up_to

LESSON = 5
TITLE = "LeetCode 2601. Prime Subtraction Operation"
URL = "https://leetcode.com/problems/prime-subtraction-operation/"

PRIMES = primes_up_to(1000)


def solve(nums):
    prev = 0
    for x in nums:
        i = bisect_left(PRIMES, x - prev)          # primes < x - prev
        if i:
            x -= PRIMES[i - 1]
        if x <= prev:
            return False
        prev = x
    return True
