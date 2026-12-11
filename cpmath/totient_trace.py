"""Write the trace of the lesson-14 figure: totient_sieve on 1..n, one frame
per prime p up to n // 2 and one for the primes above n // 2 (each of those
changes only itself).

    python3 -m cpmath.totient_trace 30 > phi-30.json

The JSON is for the blog's nt-sieve widget: the grid 1..n in rows of 10,
with phi[m] as it stands under each m, the entries changed in the frame as
new, and the current p (or primes) as on. The loop is the one of
cpmath.totient.totient_sieve, and the trace checks that it ends with the same
table.
"""
import json
import sys

from cpmath.totient import totient_sieve


def sieve_trace(n):
    if n < 10:
        raise ValueError("need n >= 10")
    phi = list(range(n + 1))
    frames = []

    def frame(caption, on=(), new=()):
        return {"caption": caption, "on": list(on), "new": list(new),
                "labels": {str(m): str(phi[m]) for m in range(1, n + 1)}}

    frames.append(frame(f"Under each m from 1 to {n}, the table entry phi[m], which starts "
                        f"as m. The loop takes p = 2, 3, ..., {n}; an entry that still equals "
                        f"p has not been touched by a smaller prime, so p is prime."))
    late = []                                    # primes above n // 2
    skipped = []
    for p in range(2, n + 1):
        if phi[p] != p:
            skipped.append(p)
            continue
        ms = list(range(p, n + 1, p))
        if 2 * p > n:
            late.append(p)
            phi[p] -= phi[p] // p
            continue
        # an example: the largest multiple that a smaller prime has already changed
        seen = [m for m in ms if phi[m] != m]
        ex = seen[-1] if seen else ms[-1]
        before = phi[ex]
        for m in ms:
            phi[m] -= phi[m] // p
        cap = (f"p = {p}: phi[{p}] is still {p}, so {p} is prime. Each of its {len(ms)} "
               f"multiples m gets phi[m] -= phi[m] // {p}, the factor 1 - 1/{p}: for "
               f"m = {ex}, {before} - {before // p} = {phi[ex]}.")
        if skipped:
            cap += (f" Skipped since the last prime: {', '.join(map(str, skipped))}, "
                    f"changed already, so not prime.")
        skipped = []
        frames.append(frame(cap, on=[p], new=ms))
    cap = (f"p = {', '.join(map(str, late))}: prime, and above {n} / 2, so each has no other "
           f"multiple up to {n}; phi[p] becomes p - 1. The composites in between are skipped. "
           f"Every entry is now phi(m).")
    frames.append(frame(cap, on=late, new=late))
    assert phi == totient_sieve(n)
    return {"n": n, "cols": 10, "frames": frames}


def main(argv):
    if len(argv) != 1:
        sys.exit("usage: python3 -m cpmath.totient_trace N")
    trace = sieve_trace(int(argv[0]))
    trace["command"] = "python3 -m cpmath.totient_trace " + " ".join(argv)
    trace["ms"] = 3200
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
