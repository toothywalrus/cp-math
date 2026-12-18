"""Advent of Code 2025, day 2, part 2: the sum of the IDs in some ranges
that are a shorter block of digits repeated at least twice.

Lesson 22. An L-digit number is a block of b digits repeated L / b times
exactly when it is a multiple of (10^L - 1) / (10^b - 1). An ID may repeat
with several block lengths, all divisors of L. Those lengths are closed under
gcd, so inclusion-exclusion over the divisors of L leaves the sign
-mu(L / b) for each block length b < L. No ID is visited.

The part 2 example comes from a public repository of solutions,
maneatingape/advent-of-code-rust on GitHub, in tests/year2025/day02.rs.
"""
from cpmath.division import ceil_div
from cpmath.mobius import mobius
from cpmath.trial_division import divisors

LESSON = 22
TITLE = "Advent of Code 2025, day 2: Gift Shop, part 2"
URL = "https://adventofcode.com/2025/day/2"


def sum_of_multiples(lo, hi, m):
    a, b = ceil_div(lo, m), hi // m
    return m * (a + b) * (b - a + 1) // 2 if a <= b else 0


def solve(text):
    total = 0
    for part in text.replace("\n", "").split(","):
        if not part:
            continue
        lo, hi = map(int, part.split("-"))
        for L in range(len(str(lo)), len(str(hi)) + 1):
            first, last = max(lo, 10 ** (L - 1)), min(hi, 10 ** L - 1)
            for b in divisors(L):
                if b < L:
                    m = (10 ** L - 1) // (10 ** b - 1)
                    total -= mobius(L // b) * sum_of_multiples(first, last, m)
    return total
