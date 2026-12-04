"""Advent of Code 2020, day 13, part 1: the first bus after time t.

Lesson 2. Bus b next leaves at ceil(t / b) * b, so the wait is
ceil_div(t, b) * b - t; no floats, no loop over the minutes.
"""
from cpmath.division import ceil_div

LESSON = 2
TITLE = "Advent of Code 2020, day 13: Shuttle Search, part 1"
URL = "https://adventofcode.com/2020/day/13"


def solve(text):
    first, second = text.split()
    t = int(first)
    buses = [int(b) for b in second.split(",") if b != "x"]
    wait, bus = min((ceil_div(t, b) * b - t, b) for b in buses)
    return wait * bus
