"""Write the trace of the lesson-17 figure: baby-step giant-step for the
smallest x with a**x == b (mod m), gcd(a, m) = 1, for the blog's board
widget.

    python3 -m cpmath.bsgs_trace 5 6 23 > bsgs-5-6-23.json

One frame per baby step (a**j for j = 0..n-1 into the table), one for the
giant factor a**(-n), and one per giant step (b * a**(-n i), looked up in
the table) until the two meet. The steps are those of
cpmath.discrete_log.discrete_log_coprime, and the trace checks that it ends
with the same answer.
"""
import json
import sys

from cpmath.discrete_log import discrete_log_coprime
from cpmath.division import isqrt
from cpmath.gcd import gcd
from cpmath.inverse import inverse
from cpmath.power import pow_mod


def bsgs_trace(a, b, m):
    if gcd(a, m) != 1 or m < 2:
        raise ValueError("need gcd(a, m) = 1 and m >= 2")
    n = isqrt(m - 1) + 1
    baby_rows, giant_rows = [], []
    frames = []

    def blocks(baby_on=None, giant_on=None, baby_new=False, note=None):
        # on: the row this step is about; new: the baby row just added
        def baby_class(k, r):
            if r[1] == baby_on:
                return "on"
            return "new" if baby_new and k == len(baby_rows) - 1 else ""
        out = [{"label": f"baby steps: {a}^j mod {m}",
                "table": {"cols": ["j", f"{a}^j"],
                          "rows": [{"v": r, "c": baby_class(k, r)} for k, r in enumerate(baby_rows)]}}]
        if giant_rows:
            out.append({"label": f"giant steps: {b}·{a}^(-{n}i) mod {m}",
                        "table": {"cols": ["i", "value", "in the table?"],
                                  "rows": [{"v": r, "c": "on" if k == giant_on else ""}
                                           for k, r in enumerate(giant_rows)]}})
        if note:
            out.append({"text": note})
        return out

    frames.append({"caption": f"Find the smallest x with {a}^x ≡ {b} (mod {m}). n = {n}, the smallest "
                              f"with n·n ≥ {m}, so every candidate x < {n * n} is {n} i + j with "
                              f"0 ≤ i, j < {n}.",
                   "blocks": blocks()})
    x, baby = 1 % m, {}
    for j in range(n):
        baby.setdefault(x, j)
        baby_rows.append([j, x])
        frames.append({"caption": f"Baby step j = {j}: store {a}^{j} ≡ {x} (mod {m}) with its exponent."
                                  + (" Each new one is the last times " + str(a) + "." if j == 1 else ""),
                       "blocks": blocks(baby_new=True)})
        x = x * a % m
    an = pow_mod(a, n, m)
    giant = inverse(an, m)
    frames.append({"caption": f"The giant factor: {a}^{n} ≡ {an}, and its inverse (lesson 13) is "
                              f"{a}^(-{n}) ≡ {giant} (mod {m}). Multiplying by it moves {n} exponents back.",
                   "blocks": blocks(note=f"{a}^(-{n}) ≡ {giant} (mod {m})")})
    y = b % m
    result = None
    for i in range(n):
        hit = y in baby
        giant_rows.append([i, y, f"yes, j = {baby[y]}" if hit else "no"])
        if hit:
            j = baby[y]
            result = i * n + j
            frames.append({"caption": f"Giant step i = {i}: {b}·{a}^(-{n}·{i}) ≡ {y}, which is in the table "
                                      f"as {a}^{j}. So {a}^({n}·{i} + {j}) ≡ {b}: x = {result}. No smaller "
                                      f"i matched, and j = {j} is the smallest exponent with this value.",
                           "blocks": blocks(baby_on=y, giant_on=i,
                                            note=f"x = {n}·{i} + {j} = {result}; check: "
                                                 f"{a}^{result} mod {m} = {pow_mod(a, result, m)}")})
            break
        frames.append({"caption": f"Giant step i = {i}: {b}·{a}^(-{n}·{i}) ≡ {y} (mod {m}) is not in the "
                                  f"table, so no x = {n}·{i} + j with j < {n} works. Multiply by {giant}.",
                       "blocks": blocks(giant_on=i)})
        y = y * giant % m
    if result is None:
        frames.append({"caption": f"All {n} giant steps missed: no x works.", "blocks": blocks()})
    assert result == discrete_log_coprime(a, b, m)
    return {"frames": frames, "result": result}


def main(argv):
    if len(argv) != 3:
        sys.exit("usage: python3 -m cpmath.bsgs_trace A B M")
    a, b, m = map(int, argv)
    trace = bsgs_trace(a, b, m)
    trace["command"] = "python3 -m cpmath.bsgs_trace " + " ".join(argv)
    trace["ms"] = 2500
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
