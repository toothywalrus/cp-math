"""LeetCode 914, X of a Kind in a Deck of Cards.

Lesson 1: a group size X > 1 must divide every card's count, so it exists
exactly when the gcd of the counts is at least 2."""
from collections import Counter
from functools import reduce

from cpmath.gcd import gcd

LESSON = 1
TITLE = "LeetCode 914. X of a Kind in a Deck of Cards"
URL = "https://leetcode.com/problems/x-of-a-kind-in-a-deck-of-cards/"


def solve(deck):
    return reduce(gcd, Counter(deck).values(), 0) >= 2
