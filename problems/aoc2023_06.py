"""Advent of Code 2023, day 6, part 1: ways to beat each race's record.

Lesson 2. Holding the button t of T ms goes t(T - t), which beats D when
t^2 - T t + D < 0, between the roots (T -+ sqrt(T^2 - 4D)) / 2. With
s = isqrt(T^2 - 4D), the smaller root r lies in ((T - s - 1)/2, (T - s)/2],
so the first winning t is (T - s) // 2 or at most two more; the winners are
symmetric about T/2, so they number T - 2 lo + 1. All in integers.
"""
from math import prod

from cpmath.division import isqrt

LESSON = 2
TITLE = "Advent of Code 2023, day 6: Wait For It, part 1"
URL = "https://adventofcode.com/2023/day/6"


def ways(T, D):
    disc = T * T - 4 * D
    if disc <= 0:
        return 0
    lo = (T - isqrt(disc)) // 2
    while lo <= T // 2 and lo * (T - lo) <= D:
        lo += 1
    return T - 2 * lo + 1 if lo <= T // 2 else 0


def solve(text):
    times, dists = ([int(v) for v in line.split()[1:]] for line in text.splitlines()[:2])
    return prod(ways(T, D) for T, D in zip(times, dists))
