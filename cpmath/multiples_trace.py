"""Write the trace of the lesson-2 figure: counting the multiples of k in
[lo, hi] on a number line, with floor division and with C++'s truncation.

    python3 -m cpmath.multiples_trace -9 13 4 > multiples.json

The JSON is what the blog's nt-numberline widget draws. A frame has
  "range": [lo, hi] or null          the interval, outlined
  "cells": {x: "on", "new" or "on new"}  integers to mark (others plain)
  "below": {x: "text"}               a label under an integer
  "above": [[x, "text"], ...]        a pointer above an integer
and the trace has "from"/"to", the integers drawn.
"""
import json
import sys

from cpmath.division import count_multiples, trunc_div


def multiples_trace(lo, hi, k):
    if not (k > 0 and lo <= hi):
        raise ValueError("need k > 0 and lo <= hi")
    a, b = hi // k, (lo - 1) // k
    ta, tb = trunc_div(hi, k), trunc_div(lo - 1, k)
    left = min(lo - 1, k * b) - 1
    right = max(hi, k * a) + 1
    mults = [x for x in range(left, right + 1) if x % k == 0]
    inside = [x for x in mults if lo <= x <= hi]
    idx = {x: f"{x // k}" for x in mults}

    def p(j):
        return f"({j})" if j < 0 else f"{j}"
    frames = []

    def frame(caption, cells=None, below=None, above=None, rng=True):
        frames.append({
            "caption": caption,
            "range": [lo, hi] if rng else None,
            "cells": {str(x): c for x, c in (cells or {}).items()},
            "below": {str(x): t for x, t in (below or {}).items()},
            "above": [[x, t] for x, t in (above or [])],
        })

    frame(f"Which integers in [{lo}, {hi}] are multiples of {k}? Counting by hand works "
          f"for a short range, not for one of length 10^18.")
    frame(f"The multiples of {k} are {k}·j for integers j. Under each one is its j. "
          f"The ones in the range are marked.",
          cells={x: "on" for x in inside}, below=idx)
    frame(f"floor({hi} / {k}) = {a}: the largest multiple of {k} that is at most {hi} is "
          f"{k}·{p(a)} = {k * a}.",
          cells={**{x: "on" for x in inside}, k * a: "on new"}, below=idx,
          above=[(k * a, f"{hi} // {k} = {a}")])
    frame(f"floor(({lo} - 1) / {k}) = floor({lo - 1} / {k}) = {b}: the largest multiple "
          f"at most {lo - 1}, just left of the range, is {k}·{p(b)} = {k * b}.",
          cells={**{x: "on" for x in inside}, k * b: "new"}, below=idx,
          above=[(k * a, f"{hi} // {k} = {a}"), (k * b, f"{lo - 1} // {k} = {b}")])
    frame(f"So the multiples in the range are j = {b + 1} to {a}: "
          f"{a} - {p(b)} = {a - b} of them.",
          cells={x: "on" for x in inside}, below=idx,
          above=[(k * a, f"{hi} // {k} = {a}"), (k * b, f"{lo - 1} // {k} = {b}")])
    if (ta, tb) == (a, b):
        frame(f"C++'s / truncates toward zero, which agrees with the floor here "
              f"({hi} / {k} = {ta}, {lo - 1} / {k} = {tb}), so the count is the same.",
              cells={x: "on" for x in inside}, below=idx,
              above=[(k * ta, f"{hi} / {k} = {ta}"), (k * tb, f"{lo - 1} / {k} = {tb}")])
        return {"from": left, "to": right, "k": k, "count": count_multiples(lo, hi, k),
                "count_trunc": ta - tb, "frames": frames}
    frame(f"C++'s {lo - 1} / {k} truncates toward zero and gives {tb}, i.e. {k}·{p(tb)} = "
          f"{k * tb}, which is inside the range. Then {ta} - {p(tb)} = {ta - tb}: "
          f"{k * tb} is missed.",
          cells={**{x: "on" for x in inside}, k * tb: "new"}, below=idx,
          above=[(k * ta, f"{hi} / {k} = {ta}"), (k * tb, f"{lo - 1} / {k} = {tb}")])
    return {"from": left, "to": right, "k": k, "count": count_multiples(lo, hi, k),
            "count_trunc": ta - tb, "frames": frames}


def main(argv):
    if len(argv) != 3:
        sys.exit("usage: python3 -m cpmath.multiples_trace LO HI K   (K >= 1, LO <= HI)")
    lo, hi, k = map(int, argv)
    trace = multiples_trace(lo, hi, k)
    trace["command"] = f"python3 -m cpmath.multiples_trace {lo} {hi} {k}"
    trace["ms"] = 2600
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
