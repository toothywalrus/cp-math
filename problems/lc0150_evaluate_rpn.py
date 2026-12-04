"""LeetCode 150, Evaluate Reverse Polish Notation.

Lesson 2: the problem's division truncates toward zero, which Python's //
does not do for negative operands; trunc_div does."""
from cpmath.division import trunc_div

LESSON = 2
TITLE = "LeetCode 150. Evaluate Reverse Polish Notation"
URL = "https://leetcode.com/problems/evaluate-reverse-polish-notation/"

OPS = {"+": lambda a, b: a + b, "-": lambda a, b: a - b,
       "*": lambda a, b: a * b, "/": trunc_div}


def solve(tokens):
    stack = []
    for t in tokens:
        if t in OPS:
            b = stack.pop()
            stack.append(OPS[t](stack.pop(), b))
        else:
            stack.append(int(t))
    return stack[-1]
