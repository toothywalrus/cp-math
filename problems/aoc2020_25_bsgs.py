"""Advent of Code 2020, day 25: Combo Breaker, part 1, by baby-step giant-step.

Lesson 17: the loop size is the smallest x with 7**x == public key
(mod 20201227), a discrete logarithm, and 20201227 is prime, so
discrete_log finds it with about sqrt(20201227) multiplications. The key is
then one power (lesson 12). Lesson 12's solver (aoc2020_25) finds the same
loop size by multiplying one step at a time.
"""
from cpmath.discrete_log import discrete_log
from cpmath.power import pow_mod

LESSON = 17
TITLE = "Advent of Code 2020, day 25: Combo Breaker, part 1 (baby-step giant-step)"
URL = "https://adventofcode.com/2020/day/25"
DATA = "aoc2020_25"

M = 20201227


def solve(text):
    card, door = map(int, text.split())
    return pow_mod(door, discrete_log(7, card, M), M)
