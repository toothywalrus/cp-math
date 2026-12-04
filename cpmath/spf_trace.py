"""Write the trace of the lesson-7 figure: building the smallest-prime-
factor table for 1..n, then factoring x by following it.

    python3 -m cpmath.spf_trace 100 90 > spf-100-90.json

The JSON is for the blog's nt-sieve widget. The first frames follow the
loop of cpmath.spf.spf_sieve, one per prime p with p*p <= n, labelling each
number with the spf written so far; the last ones follow
cpmath.spf.factorize_spf on x. The trace checks both against the library.
"""
import json
import sys

from cpmath.spf import factorize_spf, spf_sieve


def spf_trace(n, x):
    if n < 4 or not 2 <= x <= n:
        raise ValueError("need n >= 4 and 2 <= x <= n")
    spf = list(range(n + 1))
    labels = {}
    frames = [{"caption": f"Start with spf[m] = m for every m up to {n}. The sieve of Eratosthenes "
                          f"will overwrite spf[m] once, with the first prime that crosses m out.",
               "dim": [1], "crossed": [], "new": [], "on": [], "labels": {}}]
    p = 2
    while p * p <= n:
        if spf[p] == p:
            new, skipped = [], 0
            for m in range(p * p, n + 1, p):
                if spf[m] == m:
                    spf[m] = p
                    new.append(m)
                    labels[str(m)] = str(p)
                else:
                    skipped += 1
            cap = (f"p = {p}: spf[{p}] = {p}, so {p} is prime. Of its multiples from {p * p} on, "
                   f"write spf = {p} into the {len(new)} still unclaimed")
            cap += (f"; {skipped} already hold a smaller prime and keep it." if skipped else ".")
            frames.append({"caption": cap, "dim": [1], "crossed": sorted(int(k) for k in labels),
                           "new": new, "on": [p], "labels": dict(labels)})
        p += 1
    crossed = sorted(int(k) for k in labels)
    frames.append({"caption": f"p = {p}: {p}·{p} > {n}, so the table is done. Every number "
                              f"from 2 without a label is prime and is its own smallest prime "
                              f"factor.",
                   "dim": [1], "crossed": crossed, "new": [], "on": [], "labels": dict(labels)})
    assert spf == spf_sieve(n)

    factors, path, y = [], [x], x
    frames.append({"caption": f"Factor x = {x} with the table: look up spf[x], divide, repeat until 1.",
                   "dim": [1], "crossed": crossed, "new": [], "on": [x], "labels": dict(labels)})
    while y > 1:
        q = spf[y]
        z = y // q
        factors.append(q)
        path.append(z)
        nxt = (f"x = {z}." if z > 1 else "x = 1: done.")
        frames.append({"caption": f"spf[{y}] = {q}: {q} is a prime factor. {y} / {q} = {z}, so {nxt} "
                                  f"Factors so far: {' · '.join(map(str, factors))}.",
                       "dim": [1], "crossed": crossed, "new": [m for m in path[:-1]],
                       "on": [z] if z > 1 else [], "labels": dict(labels)})
        y = z
    frames[-1]["caption"] += f" {len(factors)} divisions for {x} = {' · '.join(map(str, factors))}."
    want = [p for p, e in factorize_spf(x, spf) for _ in range(e)]
    assert factors == want
    return {"n": n, "x": x, "cols": 10, "factors": factors, "frames": frames}


def main(argv):
    if len(argv) != 2:
        sys.exit("usage: python3 -m cpmath.spf_trace N X   (4 <= N, best at most 100; 2 <= X <= N)")
    n, x = int(argv[0]), int(argv[1])
    trace = spf_trace(n, x)
    trace["command"] = f"python3 -m cpmath.spf_trace {n} {x}"
    trace["ms"] = 3000
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
