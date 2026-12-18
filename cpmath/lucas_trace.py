"""Write the trace of the lesson-20 figure: C(n, k) mod p digit by digit in
base p, for the blog's board widget.

    python3 -m cpmath.lucas_trace 7 2026 505 508 > lucas-2026-mod-7.json

Arguments: the prime p, n, and one or more values of k. For each k, one frame
shows the digits and then one frame per digit, lowest first, multiplies in
that digit's binomial coefficient, stopping at a zero. Every result is
checked against cpmath.lucas and math.comb.
"""
import json
import math
import sys

from cpmath.lucas import Lucas, base_digits


def lucas_trace(p, n, ks):
    lucas = Lucas(p)
    nd = base_digits(n, p)
    frames, results = [], []
    for k in ks:
        kd = base_digits(k, p)
        kd += [0] * (len(nd) - len(kd))
        shown = []                                  # (small binomial mod p, running product)

        def block(active=None):
            rows = []
            for i, (a, b) in enumerate(zip(nd, kd)):
                c, r = shown[i] if i < len(shown) else ("", "")
                rows.append({"v": [i, a, b, c, r], "c": "new" if i == active else ""})
            return [{"label": f"C({n}, {k}) mod {p}",
                     "table": {"cols": ["i", "nᵢ", "kᵢ", "C(nᵢ, kᵢ)", "r"], "rows": rows}}]

        frames.append({"caption": f"The digits in base {p}, lowest first (i = 0 is the units digit): "
                                  f"{n} is {''.join(map(str, nd[::-1]))} and {k} is "
                                  f"{''.join(map(str, kd[::-1]))}. The running product r starts at 1.",
                       "blocks": block()})
        r = 1
        for i, (a, b) in enumerate(zip(nd, kd)):
            exact = math.comb(a, b)
            before, r = r, r * exact % p
            shown.append((exact % p, r))
            if b > a:
                cap = (f"Digit {i}: C({a}, {b}) = 0, because {b} > {a}. The product is 0 and the "
                       f"remaining digits do not matter: {p} divides C({n}, {k}).")
            else:
                small = f"C({a}, {b}) = {exact}" + (f" ≡ {exact % p}" if exact >= p else "")
                cap = f"Digit {i}: {small}; r = {before} · {exact % p} = {before * (exact % p)}"
                cap += f" ≡ {r} (mod {p})." if before * (exact % p) >= p else "."
                if i == len(nd) - 1:
                    cap += f" That was the last digit: C({n}, {k}) ≡ {r} (mod {p})."
            frames.append({"caption": cap, "blocks": block(i)})
            if b > a:
                break
        assert r == lucas.C(n, k) == math.comb(n, k) % p
        results.append(r)
    return {"frames": frames, "results": results}


def main(argv):
    if len(argv) < 3:
        sys.exit("usage: python3 -m cpmath.lucas_trace P N K [K ...]")
    p, n, *ks = map(int, argv)
    trace = lucas_trace(p, n, ks)
    trace["command"] = "python3 -m cpmath.lucas_trace " + " ".join(argv)
    trace["ms"] = 2500
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
