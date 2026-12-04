"""Advent of Code 2025, day 2, part 1: the sum of the IDs in some ranges
that are a block of digits written twice.

Lesson 2. A 2k-digit number made of a k-digit block X written twice is
X * (10^k + 1). So in each range, and for each k, the IDs are the multiples
of m = 10^k + 1 between max(lo, 10^(2k-1)) and min(hi, 10^(2k) - 1): the
blocks X run from ceil_div(lo', m) to hi' // m, and their sum is an
arithmetic series. No ID is visited.
"""
from cpmath.division import ceil_div

LESSON = 2
TITLE = "Advent of Code 2025, day 2: Gift Shop, part 1"
URL = "https://adventofcode.com/2025/day/2"


def solve(text):
    total = 0
    for part in text.replace("\n", "").split(","):
        if not part:
            continue
        lo, hi = map(int, part.split("-"))
        k = 1
        while 10 ** (2 * k - 1) <= hi:
            m = 10 ** k + 1
            a = ceil_div(max(lo, 10 ** (2 * k - 1)), m)
            b = min(hi, 10 ** (2 * k) - 1) // m
            if a <= b:
                total += m * (a + b) * (b - a + 1) // 2
            k += 1
    return total
