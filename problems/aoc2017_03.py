"""Advent of Code 2017, day 3, part 1: distance from square n of the spiral
to the centre.

Lesson 2. Ring k of the spiral ends at (2k + 1)^2, so n lies on ring
k = ceil((ceil_sqrt(n) - 1) / 2). The ring's 8k squares are four sides of
2k; the distance is k plus how far n is from the middle of its side.
"""
from cpmath.division import ceil_div, ceil_sqrt

LESSON = 2
TITLE = "Advent of Code 2017, day 3: Spiral Memory, part 1"
URL = "https://adventofcode.com/2017/day/3"


def solve(text):
    n = int(text)
    if n == 1:
        return 0
    k = ceil_div(ceil_sqrt(n) - 1, 2)
    offset = (n - (2 * k - 1) ** 2 - 1) % (2 * k)   # place along its side
    return k + abs(offset - (k - 1))
