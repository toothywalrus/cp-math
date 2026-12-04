"""Write the trace of the lesson-9 figure: the harmonic-series sieve of
d(m) on 1..n, one frame per i up to n // 2, then one for all larger i.

    python3 -m cpmath.divisor_sieve_trace 30 > divisors-30.json

The JSON is for the blog's nt-sieve widget. The label under m is the
number of divisors of m counted so far. The loop is the one of
cpmath.divisors.divisor_count_sieve, and the trace checks that it ends
with the same table.
"""
import json
import sys

from cpmath.divisors import divisor_count_sieve


def divisor_sieve_trace(n):
    if n < 4:
        raise ValueError("need n >= 4")
    d = [0] * (n + 1)
    frames = []

    def frame(caption, on=(), new=()):
        return {"caption": caption, "new": sorted(new), "on": list(on),
                "labels": {str(m): str(d[m]) for m in range(1, n + 1) if d[m]}}

    frames.append(frame(f"Count the divisors of every m from 1 to {n} at once: each i adds 1 "
                        f"to every multiple of i. Nothing is counted yet."))
    steps = 0
    for i in range(1, n // 2 + 1):
        ms = list(range(i, n + 1, i))
        for m in ms:
            d[m] += 1
        steps += len(ms)
        shown = ", ".join(map(str, ms[:4])) + (", ..." if len(ms) > 4 else "")
        frames.append(frame(f"i = {i}: add 1 to {shown}"
                            f"{f' up to {ms[-1]}' if len(ms) > 4 else ''}, the {n} // {i} = "
                            f"{len(ms)} multiples of {i}. Steps so far: {steps}.",
                            on=[i], new=ms))
    big = list(range(n // 2 + 1, n + 1))
    for m in big:
        d[m] += 1
    steps += len(big)
    frames.append(frame(f"i = {big[0]} to {n}: each has one multiple up to {n}, itself, so "
                        f"each adds 1 to itself. Steps: {steps}, the sum of all the labels.",
                        on=big, new=big))
    most = max(d)
    tops = [str(m) for m in range(1, n + 1) if d[m] == most]
    who = tops[0] + " has" if len(tops) == 1 else ", ".join(tops[:-1]) + " and " + tops[-1] + " have"
    primes = [m for m in range(2, n + 1) if d[m] == 2]
    frames.append(frame(f"Done. The {len(primes)} numbers with 2 divisors are the primes; "
                        f"{who} the most, {most}.",
                        on=[m for m in range(1, n + 1) if d[m] == most]))
    assert d == divisor_count_sieve(n)
    return {"n": n, "cols": 10, "steps": steps, "frames": frames}


def main(argv):
    if len(argv) != 1:
        sys.exit("usage: python3 -m cpmath.divisor_sieve_trace N   (4 <= N, best at most 100)")
    n = int(argv[0])
    trace = divisor_sieve_trace(n)
    trace["command"] = f"python3 -m cpmath.divisor_sieve_trace {n}"
    trace["ms"] = 2000
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
