"""Write the trace of the lesson-4 figure: factoring n by trial division,
one frame per divisor tried.

    python3 -m cpmath.factor_trace 8730 > factor-8730.json

The JSON is for the blog's general board widget. It follows the loop of
cpmath.trial_division.factorize step by step (2, then odd d) and checks
that it ends with the same factorization.
"""
import json
import sys

from cpmath.trial_division import factorize


def factor_trace(n0):
    if n0 < 2:
        raise ValueError("need n >= 2")
    n, d = n0, 2
    tried = []
    factors = []
    frames = []

    def blocks(note, current=None):
        row = [{"t": str(x), "c": ("on" if x == current else
                                   "new" if any(p == x for p, _ in factors) else "")}
               for x in tried]
        return [
            {"label": "d tried so far (factors found are marked)", "row": row or [{"t": "none"}]},
            {"label": f"n left: {n}"},
            {"label": "factors", "table": {"cols": ["p", "e"],
                                           "rows": [{"v": [p, e]} for p, e in factors] or [{"v": ["", ""]}]}},
            {"label": note},
        ]

    frames.append({"caption": f"Factor {n0}: try d = 2, 3, 5, 7, 9, ... while d·d <= n, "
                              f"dividing out each d as often as it goes.",
                   "blocks": blocks("start")})
    while d * d <= n:
        tried.append(d)
        if n % d == 0:
            e, before = 0, n
            while n % d == 0:
                n //= d
                e += 1
            factors.append((d, e))
            cap = (f"d = {d}: {d}·{d} = {d * d} <= {before}, and {d} divides {before}, "
                   f"{e} time{'s' if e > 1 else ''}: n becomes {n}." + (
                       f" {d} is prime: n has no prime factor below {d} any more." if d > 2 else ""))
            note = f"{d}·{d} = {d * d} <= {before}: divide by {d}"
        else:
            cap = f"d = {d}: {d}·{d} = {d * d} <= {n}, but {d} does not divide {n}."
            p = next((q for q in range(2, d) if d % q == 0), None)
            if p:
                cap += (f" It could not: {d} has the prime factor {p}, and n has no "
                        f"factor {p} left.")
            note = f"{d}·{d} = {d * d} <= {n}: no"
        frames.append({"caption": cap, "blocks": blocks(note, d)})
        d += 1 if d == 2 else 2
    if n > 1:
        factors.append((n, 1))
        cap = (f"d = {d}: {d}·{d} = {d * d} > {n}, so the loop stops. What is left, {n}, has no "
               f"prime factor below {d}, so it is prime.")
    else:
        cap = f"d = {d}: n is 1, so the loop stops."
    frames.append({"caption": cap, "blocks": blocks(f"{d}·{d} = {d * d} > {n}: stop")})
    assert factors == factorize(n0)
    return {"n": n0, "factors": factors, "frames": frames}


def main(argv):
    if len(argv) != 1:
        sys.exit("usage: python3 -m cpmath.factor_trace N   (N >= 2)")
    n = int(argv[0])
    trace = factor_trace(n)
    trace["command"] = f"python3 -m cpmath.factor_trace {n}"
    trace["ms"] = 3000
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
