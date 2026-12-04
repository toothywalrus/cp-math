"""Advent of Code 2025, day 1, part 2: how many clicks land on 0, also in
the middle of a rotation.

Lesson 2. On the unwrapped number line a turn right by d from p visits
p + 1, ..., p + d, and the dial shows 0 exactly at the multiples of 100;
a turn left visits p - d, ..., p - 1. So each turn adds
count_multiples(lo, hi, 100), which handles the negative ranges too.

Part 2's text is behind a login. The expected answers in the test data
come from two public write-ups: the Dyalog blog
(https://www.dyalog.com/blog/2025/12/10/) gives part 2's answer on the
example rotations of the part 1 page, and the Scala Center's write-up
(https://scalacenter.github.io/scala-advent-of-code/2025/puzzles/day01)
gives two single turns, one each way, from a start other than the usual
one (hence the `start` argument).
"""
from cpmath.division import count_multiples

LESSON = 2
TITLE = "Advent of Code 2025, day 1: Secret Entrance, part 2"
URL = "https://adventofcode.com/2025/day/1"


def solve(text, start=50):
    p, zeros = start, 0
    for line in text.split():
        d = int(line[1:])
        if line[0] == "R":
            zeros += count_multiples(p + 1, p + d, 100)
            p += d
        else:
            zeros += count_multiples(p - d, p - 1, 100)
            p -= d
    return zeros
