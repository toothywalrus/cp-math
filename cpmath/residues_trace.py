"""Write the trace of the lesson-11 figure: the integers lo..hi in rows of
m, so that each column is one residue class mod m.

    python3 -m cpmath.residues_trace -15 19 5 > residues-5.json

The JSON is for the blog's nt-sieve widget ("first" starts the grid at lo,
which must be a multiple of m so that column j holds the class of j). The
labels are Python's x % m, then C++'s remainder (trunc_mod, lesson 2), then
the corrected one; the last frames add and multiply two classes. Every
residue in a caption is computed here, not typed.
"""
import json
import sys

from cpmath.division import trunc_mod


def residues_trace(lo, hi, m):
    if not (m >= 2 and lo % m == 0 and lo < 0 < hi):
        raise ValueError("need m >= 2, lo < 0 < hi and lo a multiple of m")
    xs = range(lo, hi + 1)
    py = {str(x): str(x % m) for x in xs}
    c = {str(x): str(trunc_mod(x, m)) for x in xs}
    r = 3 % m
    cls = [x for x in xs if x % m == r]
    negs = [x for x in cls if x < 0]
    wrong = [x for x in xs if trunc_mod(x, m) != x % m]
    frames = []

    def frame(caption, labels=None, on=(), new=()):
        frames.append({"caption": caption, "labels": labels or {}, "on": list(on), "new": list(new)})

    frame(f"The integers {lo} to {hi} in rows of {m}. Going down a column adds {m}, "
          f"so the numbers in one column differ by multiples of {m}.")
    frame(f"Under each number, Python's x % {m}: the remainder in [0, {m}). Every column "
          f"has a single remainder, the negative rows included. Each column is one residue "
          f"class mod {m}.", py)
    frame(f"The class of {r}: {', '.join(map(str, cls))}. Any two of them differ by a "
          f"multiple of {m}, so they are congruent mod {m}, and x % {m} == {r} for each.",
          py, on=cls)
    x = r - 2 * m
    assert x in negs
    frame(f"C++'s % takes the sign of the left operand: {x} % {m} is "
          f"{trunc_mod(x, m)} there. All {len(wrong)} negative numbers off the "
          f"first column get a negative remainder, so a column now shows two values, "
          f"although {trunc_mod(x, m)} and {r} are congruent.", c, on=cls, new=wrong)
    frame(f"The fix in C++: if the remainder is negative, add {m}. That gives Python's "
          f"x % {m} back, one value per column.", py, on=cls)
    def term(y):
        return f"({y})" if y < 0 else f"{y}"

    pairs = [(8, -6), (-7, 14), (13, -1)]
    for a, b in pairs:
        assert lo <= a <= hi and lo <= b <= hi and lo <= a + b <= hi
    a, b = pairs[0]
    s = (a % m + b % m)
    frame(f"{a} + {term(b)} = {a + b}. {a} is in the class of {a % m} and {b} in the class "
          f"of {b % m}; {a % m} + {b % m} = {s}, and {s} % {m} = {s % m}, the class of "
          f"{a + b}.", py, on=[a, b], new=[a + b])
    rest = "; ".join(f"{x} + {term(y)} = {x + y}" for x, y in pairs[1:])
    frame(f"Other numbers from the same two classes: {rest}. Every such sum lands in the "
          f"class of {(a + b) % m}: the class of a sum depends only on the classes of "
          f"the terms.", py,
          on=[x for p in pairs[1:] for x in p], new=[x + y for x, y in pairs[1:]])
    prods = ", ".join(f"{x} · {term(y)} = {x * y}" for x, y in pairs)
    assert len({x * y % m for x, y in pairs}) == 1
    frame(f"Products too: {prods}, and each is {pairs[0][0] * pairs[0][1] % m} mod {m}, "
          f"the class of {a % m} · {b % m} = {(a % m) * (b % m)}.", py,
          on=[x for p in pairs for x in p],
          new=[x * y for x, y in pairs if lo <= x * y <= hi])
    return {"n": hi, "first": lo, "cols": m, "frames": frames}


def main(argv):
    if len(argv) != 3:
        sys.exit("usage: python3 -m cpmath.residues_trace LO HI M   (LO a negative multiple of M)")
    lo, hi, m = map(int, argv)
    trace = residues_trace(lo, hi, m)
    trace["command"] = f"python3 -m cpmath.residues_trace {lo} {hi} {m}"
    trace["ms"] = 3200
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
