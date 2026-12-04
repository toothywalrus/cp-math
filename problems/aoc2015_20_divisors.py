"""Advent of Code 2015, day 20, part 1, by lesson 9's divisor sieve.

Lesson 9. Every d adds itself to its multiples d, 2d, 3d, ...: the
harmonic-series sieve, n/1 + n/2 + ... + n/n = O(n log n) additions, gives
sigma(n) for every n <= N at once. (Written here: the lesson's code is not
on this branch yet.)
"""
LESSON = 9
TITLE = "Advent of Code 2015, day 20: Infinite Elves and Infinite Houses, part 1"
URL = "https://adventofcode.com/2015/day/20"
DATA = "aoc2015_20"


def divisor_sums(n):
    sigma = [0] * (n + 1)
    for d in range(1, n + 1):
        for m in range(d, n + 1, d):
            sigma[m] += d
    return sigma


def solve(target):
    target = int(target)
    sigma = divisor_sums(max(1, -(-target // 10)))
    return next(n for n in range(1, len(sigma)) if 10 * sigma[n] >= target)
