"""Advent of Code 2020, day 13: Shuttle Search, part 2.

Lesson 16. Bus b at offset i in the list must leave at t + i, so b divides
t + i: t == -i (mod b), one congruence per bus. crt merges them (the bus
numbers need not be coprime for it) and returns the smallest t >= 0. Lesson 2
listed part 1, which is a ceiling division.

Part 2's text is behind a login. The expected answers in the test data come
from a public write-up: Amos Wenger, "Day 13 (Advent of Code 2020)"
(https://fasterthanli.me/series/advent-of-code-2020/part-13), which gives
five bus lists with their answers.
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
