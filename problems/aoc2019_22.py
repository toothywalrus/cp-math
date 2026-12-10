"""Advent of Code 2019, day 22: Slam Shuffle, part 1.

Lesson 13. Each technique moves the card at position x to a x + b mod n
(new stack: -x - 1; cut k: x - k; increment k: k x), so the whole shuffle is
one such map, composed technique by technique. Part 1 asks where one card
ends up, the map itself. The example decks on the page list the card at each
final position, which is the inverse map, x = (y - b) / a mod n; their deck
has 10 cards, not a prime, so 1/a comes from extended Euclid.
"""
from cpmath.inverse import inverse

LESSON = 13
TITLE = "Advent of Code 2019, day 22: Slam Shuffle, part 1"
URL = "https://adventofcode.com/2019/day/22"


def shuffle_map(text, n):
    a, b = 1, 0
    for line in text.strip().splitlines():
        if line == "deal into new stack":
            c, d = -1, -1
        elif line.startswith("cut "):
            c, d = 1, -int(line.split()[-1])
        else:                                   # deal with increment k
            c, d = int(line.split()[-1]), 0
        a, b = c * a % n, (c * b + d) % n       # x -> c (a x + b) + d
    return a, b


def solve(text, deck_size=10007, card=2019, deck=False):
    n = deck_size
    a, b = shuffle_map(text, n)
    if deck:
        inv_a = inverse(a, n)
        return [(y - b) * inv_a % n for y in range(n)]
    return (a * card + b) % n
