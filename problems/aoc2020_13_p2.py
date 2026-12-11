"""Advent of Code 2020, day 13: Shuttle Search, part 2.

Lesson 16. Bus b at offset i in the list must leave at t + i, so b divides
t + i: t == -i (mod b), one congruence per bus. crt merges them (the bus
numbers need not be coprime for it) and returns the smallest t >= 0. Lesson 2
listed part 1, which is a ceiling division.
"""
from cpmath.crt import crt

LESSON = 16
TITLE = "Advent of Code 2020, day 13: Shuttle Search, part 2"
URL = "https://adventofcode.com/2020/day/13"


def solve(text):
    buses = text.split()[-1].split(",")         # the last line; a lone bus list works too
    residues, moduli = [], []
    for i, b in enumerate(buses):
        if b != "x":
            residues.append(-i)
            moduli.append(int(b))
    return crt(residues, moduli)[0]
