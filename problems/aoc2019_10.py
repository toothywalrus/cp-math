"""Advent of Code 2019, day 10, part 1: the asteroid that sees the most others.

Lesson 1. From one asteroid, another at offset (dx, dy) lies in the
direction (dx/g, dy/g) with g = gcd(dx, dy), and two asteroids hide each
other exactly when their reduced directions are equal. So the number seen
is the number of distinct reduced directions.
"""
from cpmath.gcd import gcd

LESSON = 1
TITLE = "Advent of Code 2019, day 10: Monitoring Station, part 1"
URL = "https://adventofcode.com/2019/day/10"


def solve(text):
    rocks = [(x, y) for y, row in enumerate(text.split())
             for x, ch in enumerate(row) if ch == "#"]
    best = 0
    for ax, ay in rocks:
        seen = set()
        for bx, by in rocks:
            if (bx, by) != (ax, ay):
                dx, dy = bx - ax, by - ay
                g = gcd(abs(dx), abs(dy))
                seen.add((dx // g, dy // g))
        best = max(best, len(seen))
    return best
