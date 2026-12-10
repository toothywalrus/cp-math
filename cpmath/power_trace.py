"""Write the trace of the lesson-12 figure: pow_mod's square-and-multiply
loop on a**n mod m, one frame per bit of n.

    python3 -m cpmath.power_trace 7 45 1000 > pow-7-45-1000.json

The JSON is for the blog's board widget: a row with the bits of n (highest
first, the current one marked), and a table with one row per step. The
values are those pow_mod computes; the last result is checked against
Python's pow.
"""
import json
import sys


def power_trace(a, n, m):
    if not (n >= 1 and m >= 2):
        raise ValueError("need n >= 1 and m >= 2")
    bits = bin(n)[2:]
    rows = []
    frames = []

    def bit_row(i):                     # i = index from the lowest bit, or None
        k = len(bits)
        return [{"t": b, "c": "on" if i is not None and k - 1 - j == i else ""}
                for j, b in enumerate(bits)]

    def table(new=None):
        return {"cols": ["i", "bit", "a^(2^i) mod m", "result"],
                "rows": [{"v": r, "c": "new" if j == new else ""} for j, r in enumerate(rows)]}

    frames.append({"caption": f"{a}^{n} mod {m}. Write n = {n} in binary: {bits}, so "
                              f"{a}^{n} is the product of {a}^(2^i) over the bits i that are 1. "
                              f"Start with result = 1 and base = {a % m}.",
                   "blocks": [{"label": f"n = {n} in binary", "row": bit_row(None)},
                              {"label": "steps", "table": table()}]})
    result, base, e, i = 1 % m, a % m, n, 0
    while e:
        bit = e & 1
        old = result
        if bit:
            result = result * base % m
        rows.append([i, bit, base, result])
        if bit:
            what = (f"bit {i} is 1, so multiply: result = {old} · {base} mod {m} = {result}.")
        else:
            what = f"bit {i} is 0, so result stays {result}."
        nxt = base * base % m
        more = (f" Square the base for the next bit: {base}^2 mod {m} = {nxt}." if e > 1
                else f" No bits left: {a}^{n} mod {m} = {result}.")
        frames.append({"caption": f"base = {a}^(2^{i}) mod {m} = {base}; " + what + more,
                       "blocks": [{"label": f"n = {n} in binary", "row": bit_row(i)},
                                  {"label": "steps", "table": table(len(rows) - 1)}]})
        base, e, i = nxt, e >> 1, i + 1
    assert result == pow(a, n, m)
    ones = bits.count("1")
    frames.append({"caption": f"{len(bits)} bits: {len(bits) - 1} squarings that were used, "
                              f"and {ones} multiplications into result, one per 1 bit "
                              f"(the first, by 1, could be skipped). Multiplying by {a} one "
                              f"factor at a time, starting from 1, would take {n}.",
                   "blocks": [{"label": f"n = {n} in binary", "row": bit_row(None)},
                              {"label": "steps", "table": table()}]})
    return {"a": a, "n": n, "m": m, "result": result, "frames": frames}


def main(argv):
    if len(argv) != 3:
        sys.exit("usage: python3 -m cpmath.power_trace A N M   (N >= 1, M >= 2)")
    a, n, m = map(int, argv)
    trace = power_trace(a, n, m)
    trace["command"] = f"python3 -m cpmath.power_trace {a} {n} {m}"
    trace["ms"] = 3000
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
