"""LeetCode 1622, Fancy Sequence.

Lesson 13. Keep one map x -> mul * x + add mod 10**9 + 7 that every stored
value still has to go through. addAll and multAll update the map in O(1).
append(val) stores the value that the map sends to val, (val - add) / mul,
with the division done as a multiplication by the inverse of mul: mul is a
product of factors from 1 to 100, never divisible by the prime, so it is
invertible.

solve(ops, args) takes the two arrays of the problem's example format, e.g.
["Fancy", "append", ...] and [[], [2], ...], and returns the list of
outputs with None for the calls that return nothing.
"""
LESSON = 13
TITLE = "LeetCode 1622. Fancy Sequence"
URL = "https://leetcode.com/problems/fancy-sequence/"

MOD = 10 ** 9 + 7


class Fancy:
    def __init__(self):
        self.vals = []
        self.mul, self.add = 1, 0

    def append(self, val):
        self.vals.append((val - self.add) * pow(self.mul, -1, MOD) % MOD)

    def addAll(self, inc):
        self.add = (self.add + inc) % MOD

    def multAll(self, m):
        self.mul = self.mul * m % MOD
        self.add = self.add * m % MOD

    def getIndex(self, idx):
        if idx >= len(self.vals):
            return -1
        return (self.vals[idx] * self.mul + self.add) % MOD


def solve(ops, args):
    out, obj = [], None
    for op, a in zip(ops, args):
        if op == "Fancy":
            obj = Fancy()
            out.append(None)
        else:
            out.append(getattr(obj, op)(*a))
    return out
