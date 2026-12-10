"""Advent of Code 2020, day 25: Combo Breaker, part 1.

Lesson 12, for the last step only: the shared key is
pow(other public key, loop size, 20201227). The loop size itself is found by
stepping the transformation one multiplication at a time until it reaches a
public key (lesson 17's baby-step giant-step would find it faster).
"""
from cpmath.power import pow_mod

LESSON = 12
TITLE = "Advent of Code 2020, day 25: Combo Breaker, part 1"
URL = "https://adventofcode.com/2020/day/25"

M = 20201227


def loop_size(public, subject=7):
    value, n = 1, 0
    while value != public:
        value = value * subject % M
        n += 1
    return n


def solve(text):
    card, door = map(int, text.split())
    return pow_mod(door, loop_size(card), M)
