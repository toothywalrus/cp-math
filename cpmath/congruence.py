"""Lesson 15: linear congruences.

Solving a x == b (mod m): when it has solutions, all of them as one residue
class mod m / gcd(a, m), the same through lesson 1's a x + m y = b, counting
the solutions in a range, and the cycles of x -> x + a (mod m).
"""
from cpmath.division import count_congruent
from cpmath.gcd import gcd, solve_linear
from cpmath.inverse import inverse


def solve_congruence(a, b, m):
    """The solutions of a*x == b (mod m), for m >= 1 and any integers a, b:
    None if there are none, else (x0, step) meaning exactly the x with
    x == x0 (mod step), where step = m // gcd(a, m) and 0 <= x0 < step.
    With g = gcd(a, m), a solution exists exactly when g divides b; then the
    congruence is equivalent to (a/g) x == b/g (mod m/g), and a/g is
    invertible mod m/g."""
    g = gcd(a, m)
    if b % g:
        return None
    step = m // g
    return (b // g) * inverse(a // g, step) % step, step


def congruence_solutions(a, b, m):
    """The solutions of a*x == b (mod m) in [0, m), increasing: gcd(a, m) of
    them, step = m // gcd(a, m) apart, or [] if there are none."""
    sol = solve_congruence(a, b, m)
    if sol is None:
        return []
    x0, step = sol
    return list(range(x0, m, step))


def solve_congruence_bezout(a, b, m):
    """The same as solve_congruence, through lesson 1: a*x == b (mod m) means
    a*x + m*y == b for some integer y."""
    sol = solve_linear(a, m, b)
    if sol is None:
        return None
    x0, _, dx, _ = sol
    step = abs(dx)
    return x0 % step, step


def count_solutions_in_range(a, b, m, lo, hi):
    """How many integers x in [lo, hi] have a*x == b (mod m)."""
    sol = solve_congruence(a, b, m)
    if sol is None or lo > hi:
        return 0
    x0, step = sol
    return count_congruent(lo, hi, x0, step)


def step_cycles(a, m):
    """The cycles of x -> (x + a) mod m on 0..m-1, each listed from its
    smallest element: gcd(a, m) cycles of m // gcd(a, m) elements, the cycle
    of s being the x with x == s (mod gcd(a, m))."""
    seen = [False] * m
    cycles = []
    for s in range(m):
        if not seen[s]:
            cycle, x = [], s
            while not seen[x]:
                seen[x] = True
                cycle.append(x)
                x = (x + a) % m
            cycles.append(cycle)
    return cycles
