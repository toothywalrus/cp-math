"""Advent of Code 2015, day 20, part 1: the first house that gets at least
a given number of presents.

Lesson 6. House n gets 10 * sigma(n) presents, and sigma is multiplicative,
so divisor_sums() gives it for every n in one linear-sieve pass. Since
sigma(n) >= n, the answer is at most ceil(target / 10).
"""
from cpmath.division import ceil_div
from cpmath.linear_sieve import divisor_sums

LESSON = 6
TITLE = "Advent of Code 2015, day 20: Infinite Elves and Infinite Houses, part 1"
URL = "https://adventofcode.com/2015/day/20"
DATA = "aoc2015_20"


def solve(target):
    sigma = divisor_sums(max(1, ceil_div(int(target), 10)))
    return next(n for n in range(1, len(sigma)) if 10 * sigma[n] >= int(target))
