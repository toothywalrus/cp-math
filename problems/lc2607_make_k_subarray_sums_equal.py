"""LeetCode 2607, Make K-Subarray Sums Equal.

Lesson 15. On the circular array, equal sums of all windows of length k means
arr[i] == arr[(i + k) % n] for every i, so all positions that i reaches by
steps of k must hold one value. i reaches j exactly when k t == j - i (mod n)
has a solution, that is when gcd(n, k) divides j - i: the positions split into
gcd(n, k) cycles (step_cycles). Within a cycle, moving every value to the
median costs least.
"""
from cpmath.congruence import step_cycles

LESSON = 15
TITLE = "LeetCode 2607. Make K-Subarray Sums Equal"
URL = "https://leetcode.com/problems/make-k-subarray-sums-equal/"


def solve(arr, k):
    total = 0
    for cycle in step_cycles(k % len(arr), len(arr)):
        values = sorted(arr[i] for i in cycle)
        median = values[len(values) // 2]
        total += sum(abs(v - median) for v in values)
    return total
