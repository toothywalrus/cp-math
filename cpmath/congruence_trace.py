"""Write the trace of the lesson-15 figure: the solutions of a x == b (mod m)
on the number line 0..m-1.

    python3 -m cpmath.congruence_trace 12 18 30 > congruence-12-18-30.json

The JSON is for the blog's nt-line widget. Under each x it shows a x mod m,
then (after dividing by g = gcd(a, m)) (a/g) x mod (m/g); it marks the
solution x0 that solve_congruence finds, then jumps by m/g to the others.
The solutions are checked against a search over 0..m-1.
"""
import json
import sys

from cpmath.congruence import solve_congruence
from cpmath.gcd import gcd
from cpmath.inverse import inverse


def congruence_trace(a, b, m):
    if not (m >= 2 and 0 < a < m and 0 <= b < m):
        raise ValueError("need m >= 2, 0 < a < m and 0 <= b < m")
    g = gcd(a, m)
    sol = solve_congruence(a, b, m)
    found = [x for x in range(m) if a * x % m == b]
    if sol is None:
        raise ValueError(f"{a} x == {b} (mod {m}) has no solution; the figure needs one")
    x0, step = sol
    assert found == list(range(x0, m, step))
    a1, b1 = a // g, b // g
    inv = inverse(a1, step)
    full = {str(x): str(a * x % m) for x in range(m)}
    reduced = {str(x): str(a1 * x % step) for x in range(m)}
    values = sorted({a * x % m for x in range(m)})
    frames = [{
        "caption": f"Solve {a} x ≡ {b} (mod {m}). Under each x from 0 to {m - 1} is {a} x mod {m}. "
                   f"The values are only {', '.join(map(str, values))}: the multiples of "
                   f"gcd({a}, {m}) = {g}, since {a} x mod {m} is {a} x - {m} y for some y, and {g} divides "
                   f"that (lesson 1). {b} is among them, so there are solutions.",
        "below": full}]
    frames.append({
        "caption": f"Divide a, b and m by {g}: {a} x ≡ {b} (mod {m}) holds exactly when "
                   f"{a1} x ≡ {b1} (mod {step}) does (cancellation, lesson 11). Under each x is now "
                   f"{a1} x mod {step}, which repeats every {step}.",
        "below": reduced})
    frames.append({
        "caption": f"gcd({a1}, {step}) = 1, so {a1} has an inverse mod {step}: {inv}, since "
                   f"{a1} · {inv} = {a1 * inv} ≡ 1. So x ≡ {b1} · {inv} = {b1 * inv} ≡ {x0} (mod {step}).",
        "below": reduced, "cells": {str(x0): "on new"}})
    arcs = []
    for k in range(1, g):
        x = x0 + k * step
        arcs.append([x - step, x, f"+{step}"])
        cells = {str(y): "on" for y in found[:k]}
        cells[str(x)] = "on new"
        frames.append({
            "caption": f"x = {x - step} + {step} = {x}: the same class mod {step}, a different residue "
                       f"mod {m}. Check: {a} · {x} = {a * x} ≡ {a * x % m} (mod {m}).",
            "below": reduced, "cells": cells, "arcs": [list(r) for r in arcs]})
    frames.append({
        "caption": f"The next jump would reach {x0 + g * step} = {x0} + {m}, which is {x0} again mod {m}. "
                   f"So there are exactly {g} = gcd({a}, {m}) solutions in 0..{m - 1}: "
                   f"{', '.join(map(str, found))}, each with {a} x mod {m} = {b}.",
        "below": full, "cells": {str(y): "on" for y in found}, "arcs": [list(r) for r in arcs]})
    return {"from": 0, "to": m - 1, "a": a, "b": b, "m": m, "solutions": found, "frames": frames}


def main(argv):
    if len(argv) != 3:
        sys.exit("usage: python3 -m cpmath.congruence_trace A B M")
    trace = congruence_trace(*map(int, argv))
    trace["command"] = "python3 -m cpmath.congruence_trace " + " ".join(argv)
    trace["ms"] = 3200
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
