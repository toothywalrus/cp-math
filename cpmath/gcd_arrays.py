"""Lesson 3: gcd over arrays and subarrays.

The gcd of a whole list, prefix and suffix gcds (the gcd of everything but
one element), the gcd of a list shifted by x through its differences, and
the gcds of all subarrays, grouped into the few runs that share a value.
The inputs are lists of integers; the subarray functions assume they are
positive.
"""
from math import gcd


def gcd_all(nums):
    """The gcd of a list (0 for an empty list). Stops early at 1, since
    the gcd cannot go lower."""
    g = 0
    for x in nums:
        g = gcd(g, x)
        if g == 1:
            break
    return g


def prefix_gcds(nums):
    """pre[i] = gcd(nums[0], ..., nums[i-1]); pre[0] = 0, the gcd of nothing."""
    pre = [0]
    for x in nums:
        pre.append(gcd(pre[-1], x))
    return pre


def suffix_gcds(nums):
    """suf[i] = gcd(nums[i], ..., nums[-1]); suf[len(nums)] = 0."""
    suf = [0] * (len(nums) + 1)
    for i in range(len(nums) - 1, -1, -1):
        suf[i] = gcd(nums[i], suf[i + 1])
    return suf


def gcd_without_each(nums):
    """out[i] = the gcd of all elements except nums[i], for every i, in
    linear time."""
    pre, suf = prefix_gcds(nums), suffix_gcds(nums)
    return [gcd(pre[i], suf[i + 1]) for i in range(len(nums))]


def shifted_gcd(nums, x):
    """gcd(nums[0] + x, ..., nums[-1] + x) for a non-empty list.

    Equals gcd(nums[0] + x, D) with D the gcd of the differences
    nums[i] - nums[0], which does not depend on x: so after O(n) work once,
    each new x costs one gcd.
    """
    d = 0
    for v in nums:
        d = gcd(d, v - nums[0])
    return gcd(nums[0] + x, d)


def subarray_gcd_runs(nums):
    """For each r, the gcds of the subarrays nums[l..r] that end at r,
    grouped into runs: a list of (g, lo, hi) meaning gcd(nums[l..r]) == g
    for every start l in [lo, hi]. Runs are in order of l; g strictly
    increases along the list and each g divides the next.

    Yields (r, runs) for r = 0, 1, ..., len(nums) - 1. For positive inputs
    each list has at most 1 + log2(nums[r]) runs.
    """
    runs = []
    for r, a in enumerate(nums):
        new = []
        for g, lo, hi in runs + [(a, r, r)]:
            g = gcd(g, a)
            if new and new[-1][0] == g:
                new[-1] = (g, new[-1][1], hi)      # same gcd: merge the runs
            else:
                new.append((g, lo, hi))
        runs = new
        yield r, runs


def count_subarrays_with_gcd(nums, k):
    """How many subarrays (contiguous, non-empty) have gcd exactly k."""
    total = 0
    for _, runs in subarray_gcd_runs(nums):
        for g, lo, hi in runs:
            if g == k:
                total += hi - lo + 1
    return total


def subarray_gcd_counts(nums):
    """A dict: every value that is the gcd of some subarray, and how many
    subarrays have it."""
    counts = {}
    for _, runs in subarray_gcd_runs(nums):
        for g, lo, hi in runs:
            counts[g] = counts.get(g, 0) + hi - lo + 1
    return counts


def shortest_subarray_with_gcd_1(nums):
    """The length of the shortest subarray whose gcd is 1, or None."""
    best = None
    for r, runs in subarray_gcd_runs(nums):
        g, lo, hi = runs[0]          # the smallest gcd: the longest subarrays
        if g == 1:
            length = r - hi + 1      # the latest start that still gives 1
            if best is None or length < best:
                best = length
    return best
