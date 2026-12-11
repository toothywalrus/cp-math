"""Write the trace of the lesson-19 figure: Pascal's triangle mod m, one
row per frame, for the blog's board widget.

    python3 -m cpmath.pascal_trace 9 6 > pascal-9-mod-6.json

Arguments: the last row n and the modulus m. Each frame adds row i, every
entry the sum of the two above it mod m, and its caption works one entry
out, next to the exact binomial coefficient. The rows are checked against
cpmath.pascal.pascal_rows and math.comb.
"""
import json
import math
import sys

from cpmath.pascal import pascal_rows


def pascal_trace(n, m):
    rows = pascal_rows(n, m)
    cols = ["n"] + [f"k={k}" if k == 0 else str(k) for k in range(n + 1)]
    frames = []

    def table(upto, src=(), dst=None):
        out = []
        for i in range(upto + 1):
            c = "new" if i == upto and upto > 0 else ""
            out.append({"v": [i] + rows[i] + [""] * (n - i), "c": c})
        return {"label": f"C(n, k) mod {m}", "table": {"cols": cols, "rows": out}}

    frames.append({"caption": f"Pascal's triangle mod {m}. Row 0 is C(0, 0) = 1. Each later row starts "
                              f"and ends with 1, and every other entry is the sum of the two above it, "
                              f"reduced mod {m}: additions only, so no inverse is needed.",
                   "blocks": [table(0)]})
    for i in range(1, n + 1):
        assert rows[i] == [math.comb(i, k) % m for k in range(i + 1)]
        if i == 1:
            cap = "Row 1: 1, 1. Every row has 1 at both ends."
        else:
            k = i // 2
            a, b = rows[i - 1][k - 1], rows[i - 1][k]
            cap = (f"Row {i}: for example C({i}, {k}) = C({i - 1}, {k - 1}) + C({i - 1}, {k}) ≡ "
                   f"{a} + {b} = {a + b} ≡ {rows[i][k]} (mod {m}); exactly, C({i}, {k}) = "
                   f"{math.comb(i, k)}, and {math.comb(i, k)} mod {m} = {math.comb(i, k) % m}.")
            zeros = [k for k in range(i + 1) if rows[i][k] == 0]
            if zeros:
                cap += f" Zeros mod {m} at k = {', '.join(map(str, zeros))}."
        frames.append({"caption": cap, "blocks": [table(i)]})
    return {"frames": frames, "rows": rows}


def main(argv):
    if len(argv) != 2:
        sys.exit("usage: python3 -m cpmath.pascal_trace N M")
    n, m = map(int, argv)
    trace = pascal_trace(n, m)
    trace["command"] = "python3 -m cpmath.pascal_trace " + " ".join(argv)
    trace["ms"] = 2500
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
