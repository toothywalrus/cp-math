"""Write the traces of the lesson-13 figures, for the blog's board widget.

    python3 -m cpmath.inverse_trace euclid 17 60 > inverse-17-60.json
    python3 -m cpmath.inverse_trace table 12 13 > inverses-13.json

euclid A M: extended Euclid on (M, A), keeping only the coefficient of A,
one frame per row: each row (r, x) has r == A * x (mod M). When r reaches 1,
x is the inverse; if the last nonzero r is above 1, there is none.

table N P: inverses_upto(N, P), one frame per i: P = q i + r, and
inv[i] = (P - q) * inv[r] mod P. Every value is checked against pow(i, -1, P).
"""
import json
import sys

from cpmath.inverse import inverses_upto


def term(v):
    return f"({v})" if v < 0 else f"{v}"


def euclid_trace(a, m):
    if not (m >= 2 and 0 < a < m):
        raise ValueError("need m >= 2 and 0 < a < m")
    rows = [[None, m, 0], [None, a, 1]]
    frames = []

    def table(new=None):
        return {"cols": ["q", "r", "x", f"{a} · x mod {m}"],
                "rows": [{"v": ["" if q is None else q, r, x, a * x % m],
                          "c": "new" if j == new else ""} for j, (q, r, x) in enumerate(rows)]}

    frames.append({"caption": f"Find x with {a} x ≡ 1 (mod {m}). Each row keeps a number r and "
                              f"an x with r ≡ {a} · x (mod {m}). The first two rows are free: "
                              f"{m} ≡ {a} · 0 and {a} ≡ {a} · 1.",
                   "blocks": [{"label": "rows", "table": table()}]})
    while rows[-1][1] != 0:
        (_, r0, x0), (_, r1, x1) = rows[-2], rows[-1]
        q = r0 // r1
        rows.append([q, r0 - q * r1, x0 - q * x1])
        r2, x2 = rows[-1][1], rows[-1][2]
        if r2 == 0:
            cap = (f"q = {r0} // {r1} = {q}, remainder 0: Euclid stops. The last nonzero "
                   f"remainder is gcd({a}, {m}) = {r1}")
            cap += (f", so its row gives the inverse: {a} · {term(x1)} ≡ 1, and "
                    f"{x1} mod {m} = {x1 % m}." if r1 == 1 else
                    f", not 1, so {a} has no inverse mod {m}.")
        else:
            cap = (f"q = {r0} // {r1} = {q}. New row = row two above minus {q} times the row "
                   f"above: r = {r0} - {q} · {r1} = {r2}, x = {x0} - {q} · {term(x1)} = {x2}. "
                   f"Check: {a} · {term(x2)} mod {m} = {a * x2 % m} = r.")
        frames.append({"caption": cap, "blocks": [{"label": "rows", "table": table(len(rows) - 1)}]})
    g, x = rows[-2][1], rows[-2][2]
    if g == 1:
        assert x % m == pow(a, -1, m)
    return {"a": a, "m": m, "gcd": g, "inverse": x % m if g == 1 else None, "frames": frames}


def table_trace(n, p):
    inv = inverses_upto(n, p)
    frames = []

    def row(i_now=None, src=None):
        cells = []
        for i in range(1, n + 1):
            known = i == 1 or (i_now is not None and i <= i_now)
            c = "new" if i == i_now else ("on" if i == src else "")
            cells.append({"t": f"{i}: {inv[i] if known else '?'}", "c": c})
        return cells

    frames.append({"caption": f"The inverses of 1 to {n} mod the prime {p}, in one pass. "
                              f"1 is its own inverse. For each next i, write {p} = q i + r with "
                              f"r < i: then q i + r ≡ 0, so 1/i ≡ -q / r, and 1/r is already known.",
                   "blocks": [{"label": f"i: 1/i mod {p}", "row": row()}]})
    for i in range(2, n + 1):
        q, r = divmod(p, i)
        assert inv[i] == (p - q) * inv[r] % p == pow(i, -1, p)
        prod = (p - q) * inv[r]
        value = f"{prod}" + (f" ≡ {inv[i]}" if prod != inv[i] else "")
        frames.append({"caption": f"i = {i}: {p} = {q} · {i} + {r}, so 1/{i} ≡ -{q} · 1/{r} ≡ "
                                  f"({p} - {q}) · {inv[r]} = {value}. "
                                  f"Check: {i} · {inv[i]} = {i * inv[i]} ≡ 1.",
                       "blocks": [{"label": f"i: 1/i mod {p}", "row": row(i, r)}]})
    frames.append({"caption": f"All {n} inverses, one multiplication and one division each. "
                              f"Every one agrees with pow(i, -1, {p}).",
                   "blocks": [{"label": f"i: 1/i mod {p}", "row": row(n)}]})
    frames[-1]["blocks"][0]["row"] = [{"t": c["t"], "c": ""} for c in frames[-1]["blocks"][0]["row"]]
    return {"n": n, "p": p, "inverses": inv[1:], "frames": frames}


def main(argv):
    if len(argv) != 3 or argv[0] not in ("euclid", "table"):
        sys.exit("usage: python3 -m cpmath.inverse_trace euclid A M | table N P")
    x, y = int(argv[1]), int(argv[2])
    trace = euclid_trace(x, y) if argv[0] == "euclid" else table_trace(x, y)
    trace["command"] = "python3 -m cpmath.inverse_trace " + " ".join(argv)
    trace["ms"] = 3200
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
