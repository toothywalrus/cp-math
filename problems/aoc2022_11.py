"""Advent of Code 2022, day 11: Monkey in the Middle.

Lesson 11, part 2. A worry level is only ever added to, multiplied, squared
and tested for divisibility by each monkey's divisor. A congruence mod M
holds mod every divisor of M, and +, * and squaring survive reduction, so
keeping each level mod the lcm of the divisors gives the same tests while the
numbers stay small. Part 1 divides by 3 after each inspection, which does not
survive reduction, so it runs on the true values for its 20 rounds.
"""
import math
import re

LESSON = 11
TITLE = "Advent of Code 2022, day 11: Monkey in the Middle, part 2"
URL = "https://adventofcode.com/2022/day/11"


def parse(text):
    monkeys = []
    for block in text.strip().split("\n\n"):
        lines = block.splitlines()
        items = [int(x) for x in re.findall(r"\d+", lines[1])]
        expr = lines[2].split("=")[1].split()           # old * 19, old + 6, old * old
        div = int(lines[3].split()[-1])
        yes, no = int(lines[4].split()[-1]), int(lines[5].split()[-1])
        monkeys.append({"items": items, "op": expr[1], "arg": expr[2],
                        "div": div, "to": (yes, no)})
    return monkeys


def solve(text, part=2):
    monkeys = parse(text)
    rounds = 20 if part == 1 else 10000
    m = math.lcm(*(mk["div"] for mk in monkeys))
    seen = [0] * len(monkeys)
    for _ in range(rounds):
        for i, mk in enumerate(monkeys):
            for old in mk["items"]:
                arg = old if mk["arg"] == "old" else int(mk["arg"])
                new = old * arg if mk["op"] == "*" else old + arg
                new = new // 3 if part == 1 else new % m
                monkeys[mk["to"][0] if new % mk["div"] == 0 else mk["to"][1]]["items"].append(new)
            seen[i] += len(mk["items"])
            mk["items"] = []
    a, b = sorted(seen)[-2:]
    return a * b
