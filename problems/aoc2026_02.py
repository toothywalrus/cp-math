"""Advent of Code 2026, day 2, part 1: the distance a robot travels round a
track of six colours.

Lesson 2. The move from colour index a to b is (b - a) % 6, or 6 when that
is 0. The difference is often negative, and Python's % still lands in 0..5;
C++'s % would not.

Checked on the examples on the page and on the owner's input, whose
expected answer is what the owner's own solution prints (no accepted answer
is recorded).
"""
LESSON = 2
TITLE = "Advent of Code 2026, day 2: Fulminating Farmland, part 1"
URL = "https://adventofcode.com/2026/day/2"


def solve(text):
    index = {c: i for i, c in enumerate("roygbv")}
    total, here = 0, 0
    for c in "".join(text.split()):
        total += (index[c] - here) % 6 or 6
        here = index[c]
    return total
