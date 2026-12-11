"""Write the trace of the lesson-16 figure: crt merging congruences one at a
time, for the blog's board widget.

    python3 -m cpmath.crt_trace 2:3 3:5 2:7 5:6 > crt-sunzi.json

Each argument A:M is the congruence x == A (mod M). One frame per merge:
the solution so far, x == a (mod m), gives the candidates a + m t; the
next congruence x == A (mod M) becomes m t == A - a (mod M), which
solve_congruence solves (lesson 15). The row shows the candidates for
t = 0..M-1 with their remainder mod M, the ones that fit marked. Each merged
result is checked against crt_pair.
"""
import json
import sys

from cpmath.congruence import solve_congruence
from cpmath.crt import crt, crt_pair
from cpmath.gcd import gcd


def crt_trace(residues, moduli):
    rows = [[i + 1, a, m, ""] for i, (a, m) in enumerate(zip(residues, moduli))]
    frames = []

    def table(cur=None):
        return {"cols": ["#", "x ≡", "mod", ""],
                "rows": [{"v": list(r), "c": "on" if j == cur else ""} for j, r in enumerate(rows)]}

    a, m = 0, 1
    frames.append({"caption": "Combine the congruences one at a time. Before the first, every integer "
                              "qualifies: x ≡ 0 (mod 1).",
                   "blocks": [{"label": "congruences", "table": table()},
                              {"label": "so far", "text": "x ≡ 0 (mod 1)"}]})
    for i, (A, M) in enumerate(zip(residues, moduli)):
        g = gcd(m, M)
        sol = solve_congruence(m, A - a, M)
        cands = [{"t": f"{a + m * t}: {(a + m * t) % M}",
                  "c": "on" if (a + m * t - A) % M == 0 else ""} for t in range(M)]
        lead = (f"Merge x ≡ {A} (mod {M}) into x ≡ {a} (mod {m}): x = {a} + {m} t, so "
                f"{m} t ≡ {A} - {a} = {A - a} (mod {M}). ")
        if sol is None:
            rows[i][3] = "no solution"
            frames.append({"caption": lead + f"gcd({m}, {M}) = {g} does not divide {A - a}: no "
                                              f"candidate fits, and the system has no solution.",
                           "blocks": [{"label": "congruences", "table": table(i)},
                                      {"label": f"candidates {a} + {m} t for t = 0..{M - 1}: value: value mod {M}",
                                       "row": cands}]})
            return {"frames": frames, "result": None}
        t0, step = sol
        new_a, new_m = (a + m * t0) % (m * step), m * step
        assert (new_a, new_m) == crt_pair(a, m, A, M)
        fits = sum(1 for c in cands if c["c"])
        if g == 1:
            how = (f"gcd({m}, {M}) = 1, so t ≡ {t0} (mod {M}) (lesson 15): exactly one of the {M} "
                   f"candidates fits.")
        else:
            how = (f"gcd({m}, {M}) = {g} divides {A - a}, so t ≡ {t0} (mod {step}) (lesson 15): "
                   f"{fits} of the {M} candidates fit, {step} apart in t, and the new modulus is "
                   f"lcm({m}, {M}) = {new_m}, not {m * M}.")
        frames.append({"caption": lead + how + f" Now x ≡ {new_a} (mod {new_m}).",
                       "blocks": [{"label": "congruences", "table": table(i)},
                                  {"label": f"candidates {a} + {m} t for t = 0..{M - 1}: value: value mod {M}",
                                   "row": cands},
                                  {"label": "so far", "text": f"x ≡ {new_a} (mod {new_m})"}]})
        rows[i][3] = "merged"
        a, m = new_a, new_m
    assert (a, m) == crt(residues, moduli)
    checks = ", ".join(f"{a} mod {M} = {a % M}" for M in moduli)
    frames.append({"caption": f"All merged: x ≡ {a} (mod {m}). Check: {checks}.",
                   "blocks": [{"label": "congruences", "table": table()},
                              {"label": "so far", "text": f"x ≡ {a} (mod {m})"}]})
    return {"frames": frames, "result": [a, m]}


def main(argv):
    if not argv:
        sys.exit("usage: python3 -m cpmath.crt_trace A:M [A:M ...]")
    pairs = [tuple(map(int, s.split(":"))) for s in argv]
    trace = crt_trace([p[0] for p in pairs], [p[1] for p in pairs])
    trace["command"] = "python3 -m cpmath.crt_trace " + " ".join(argv)
    trace["ms"] = 4000
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
