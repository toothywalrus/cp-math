"""Advent of Code 2016, day 15: Timing is Everything, part 1.

Lesson 16. Disc k (counting from 1) with n positions, at position p at time
0, is at p + t + k when a capsule dropped at time t reaches it, and must then
be at position 0: t == -(p + k) (mod n). One congruence per disc; crt gives
the smallest t >= 0.
"""
import re

from cpmath.crt import crt

LESSON = 16
TITLE = "Advent of Code 2016, day 15: Timing is Everything, part 1"
URL = "https://adventofcode.com/2016/day/15"


def solve(text):
    residues, moduli = [], []
    for k, n, p in re.findall(r"Disc #(\d+) has (\d+) positions; at time=0, it is at position (\d+)", text):
        k, n, p = int(k), int(n), int(p)
        residues.append(-(p + k))
        moduli.append(n)
    return crt(residues, moduli)[0]
