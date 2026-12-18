"""Advent of Code 2019, day 16: Flawed Frequency Transmission, part 2.

Lesson 20. In the second half of the signal a phase replaces each digit by
the sum of the digits from it to the end, mod 10. After 100 such phases the
digit t places further on counts C(99 + t, t) = C(99 + t, 99) times. Mod 2
and mod 5 that is Lucas's theorem, and the two residues give the value mod
10 (lesson 16). 99 has 7 digits in base 2 and 3 in base 5, and only the low
7 (or 3) digits of 99 + t matter, so the coefficients repeat with period
2^7 * 5^3 = 16000 in t: one table of 16000 coefficients, few of them not 0,
serves every offset.

The part 2 example comes from a public repository of solutions,
maneatingape/advent-of-code-rust on GitHub, in tests/year2019/day16.rs.
"""
from cpmath.lucas import binomial_squarefree

LESSON = 20
TITLE = "Advent of Code 2019, day 16: Flawed Frequency Transmission, part 2"
URL = "https://adventofcode.com/2019/day/16"

PHASES = 100
PERIOD = 2 ** 7 * 5 ** 3


def solve(text):
    block = [int(c) for c in text.strip()]
    offset, size = int(text[:7]), 10000 * len(block)
    if offset < size // 2:
        raise ValueError("the message must lie in the second half of the signal")
    signal = block * 10000
    terms = [(t, c) for t in range(PERIOD)
             if (c := binomial_squarefree(PHASES - 1 + t, PHASES - 1, 10))]
    message = []
    for i in range(offset, offset + 8):
        message.append(sum(c * sum(signal[i + t::PERIOD]) for t, c in terms) % 10)
    return "".join(map(str, message))
