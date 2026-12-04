"""Advent of Code 2025, day 1, part 1: how often a dial of 0..99 stops on 0.

Lesson 2. Python's % returns a value in 0..99 for a modulus of 100 even
when the running position is negative, so left turns need no special case
(C++'s % would give a negative remainder).
"""
LESSON = 2
TITLE = "Advent of Code 2025, day 1: Secret Entrance, part 1"
URL = "https://adventofcode.com/2025/day/1"


def solve(text, start=50):
    dial, zeros = start, 0
    for line in text.split():
        turn = int(line[1:]) if line[0] == "R" else -int(line[1:])
        dial = (dial + turn) % 100
        zeros += dial == 0
    return zeros
