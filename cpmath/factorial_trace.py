"""Write the trace of the lesson-18 figure: the tables of k! and 1/k! mod a
prime p for k = 0..n, as factorial_tables builds them, then one binomial
coefficient read from them; for the blog's board widget.

    python3 -m cpmath.factorial_trace 6 13 6 2 > factorials-6-13.json

Arguments: n, p, and the query n choose k. One frame per factorial
(forward), one for the power that inverts n!, one per inverse factorial
(downward), and one for the query. The trace checks its tables against
cpmath.binomial.factorial_tables and the query against math.comb.
"""
import json
import math
import sys

from cpmath.binomial import factorial_tables
from cpmath.power import pow_mod


def factorial_trace(n, p, qn, qk):
    fact = [None] * (n + 1)
    inv = [None] * (n + 1)
    frames = []

    def show(v):
        return "" if v is None else v

    def table(on=(), new=()):
        rows = []
        for k in range(n + 1):
            c = "on" if k in on else ("new" if k in new else "")
            rows.append({"v": [k, show(fact[k]), show(inv[k])], "c": c})
        return {"label": f"mod {p}", "table": {"cols": ["k", "k!", "1/k!"], "rows": rows}}

    fact[0] = 1
    frames.append({"caption": f"Tables of k! and 1/k! mod the prime {p}, for k = 0 to {n} (n < p, so "
                              f"none of these factorials is divisible by {p}). 0! = 1.",
                   "blocks": [table(new=[0])]})
    for k in range(1, n + 1):
        fact[k] = fact[k - 1] * k % p
        frames.append({"caption": f"Forward: {k}! = {k - 1}! · {k} ≡ {fact[k - 1]} · {k} = "
                                  f"{fact[k - 1] * k} ≡ {fact[k]} (mod {p}).",
                       "blocks": [table(on=[k - 1], new=[k])]})
    inv[n] = pow_mod(fact[n], p - 2, p)
    frames.append({"caption": f"The only power: 1/{n}! ≡ {fact[n]}^({p} - 2) = {fact[n]}^{p - 2} ≡ {inv[n]} "
                              f"(mod {p}), by Fermat's little theorem (lesson 13). Check: "
                              f"{fact[n]} · {inv[n]} = {fact[n] * inv[n]} ≡ {fact[n] * inv[n] % p}.",
                   "blocks": [table(on=[n], new=[n])]})
    for k in range(n, 0, -1):
        inv[k - 1] = inv[k] * k % p
        frames.append({"caption": f"Downward: 1/{k - 1}! = {k} · 1/{k}!, since {k - 1}! · {k} = {k}!. "
                                  f"{k} · {inv[k]} = {k * inv[k]} ≡ {inv[k - 1]} (mod {p}).",
                       "blocks": [table(on=[k], new=[k - 1])]})
    assert (fact, inv) == tuple(map(list, factorial_tables(n, p)))
    val = fact[qn] * inv[qk] % p * inv[qn - qk] % p
    assert val == math.comb(qn, qk) % p
    frames.append({"caption": f"A query: C({qn}, {qk}) = {qn}! · 1/{qk}! · 1/{qn - qk}! ≡ "
                              f"{fact[qn]} · {inv[qk]} · {inv[qn - qk]} ≡ {val} (mod {p}); indeed "
                              f"C({qn}, {qk}) = {math.comb(qn, qk)} ≡ {val}. Three table reads and "
                              f"two multiplications.",
                   "blocks": [table(on=sorted({qn, qk, qn - qk}))]})
    return {"frames": frames, "fact": fact, "inv_fact": inv}


def main(argv):
    if len(argv) != 4:
        sys.exit("usage: python3 -m cpmath.factorial_trace N P QN QK")
    n, p, qn, qk = map(int, argv)
    trace = factorial_trace(n, p, qn, qk)
    trace["command"] = "python3 -m cpmath.factorial_trace " + " ".join(argv)
    trace["ms"] = 2500
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
