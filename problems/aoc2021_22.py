"""Advent of Code 2021, day 22: Reactor Reboot, part 1.

Lesson 21. The cubes that are on are kept as a list of signed boxes. A new
box first meets every box in the list: the overlap is added with the opposite
sign, which takes it back out of the count, and then an "on" box is added
itself. So an overlap of j boxes is stored with the sign (-1)^(j-1), as
inclusion-exclusion asks, and empty overlaps are never stored.
"""
import re

LESSON = 21
TITLE = "Advent of Code 2021, day 22: Reactor Reboot, part 1"
URL = "https://adventofcode.com/2021/day/22"


def solve(text, limit=50):
    boxes = []                                  # (sign, (x0, x1, y0, y1, z0, z1))
    for line in text.strip().splitlines():
        new = list(map(int, re.findall(r"-?\d+", line)))
        if limit is not None:
            new = [max(v, -limit) if i % 2 == 0 else min(v, limit) for i, v in enumerate(new)]
            if any(new[i] > new[i + 1] for i in (0, 2, 4)):
                continue
        for sign, box in boxes[:]:
            cut = [max(a, b) if i % 2 == 0 else min(a, b) for i, (a, b) in enumerate(zip(box, new))]
            if all(cut[i] <= cut[i + 1] for i in (0, 2, 4)):
                boxes.append((-sign, cut))
        if line.startswith("on"):
            boxes.append((1, new))
    return sum(sign * (b[1] - b[0] + 1) * (b[3] - b[2] + 1) * (b[5] - b[4] + 1) for sign, b in boxes)
