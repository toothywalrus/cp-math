"""Write the trace of the lesson-8 figure: the segmented sieve on the window
lo..hi, one frame per base prime.

    python3 -m cpmath.segmented_trace 100 159 > segment-100-159.json

The JSON is for the blog's nt-sieve widget, which draws first..n ("first"
is lo, "n" is hi) in rows of 10. The loop is the one of
cpmath.segmented.segment, and the trace checks that it ends with the same
table.
"""
import json
import sys
from math import isqrt

from cpmath.segmented import first_multiple, segment
from cpmath.sieve import primes_up_to


def segmented_trace(lo, hi):
    if not 2 <= lo <= hi:
        raise ValueError("need 2 <= lo <= hi")
    base = primes_up_to(isqrt(hi))
    is_prime = [True] * (hi - lo + 1)
    by = {}                       # m -> the base primes that crossed it out
    frames = []

    def frame(caption, on=(), new=()):
        return {"caption": caption,
                "crossed": sorted(by),
                "new": sorted(new),
                "on": list(on),
                "labels": {str(m): " ".join(map(str, ps)) for m, ps in sorted(by.items())}}

    frames.append(frame(
        f"The window is {lo} to {hi}. isqrt({hi}) = {isqrt(hi)}, so the base primes are "
        f"{', '.join(map(str, base))}: a sieve up to {isqrt(hi)} lists them. Nothing below "
        f"{lo} is stored."))
    for p in base:
        start = first_multiple(p, lo)
        ms = list(range(start, hi + 1, p))
        for m in ms:
            is_prime[m - lo] = False
            by.setdefault(m, []).append(p)
        up = (lo + p - 1) // p * p
        if start == up:
            how = f"the first multiple of {p} at or after {lo} is {up} = {p}·{up // p}"
        else:
            how = (f"the first multiple of {p} at or after {lo} is {up}, but {p}·{p} = {start} "
                   f"is larger, and multiples below it have a smaller prime factor; "
                   f"start at {start}")
        if ms:
            list_ = ", ".join(map(str, ms[:3])) + (", ..." if len(ms) > 3 else "")
            cap = (f"p = {p}: {how}. Cross out {list_}"
                   f"{f' up to {ms[-1]}' if len(ms) > 3 else ''}: {len(ms)} "
                   f"write{'s' if len(ms) > 1 else ''}.")
        else:
            cap = f"p = {p}: {how}, past {hi}: no writes."
        frames.append(frame(cap, on=[p] if lo <= p <= hi else [], new=ms))
    primes = [lo + i for i, b in enumerate(is_prime) if b]
    frames.append(frame(
        f"Every base prime has crossed out its multiples. The {len(primes)} numbers left, "
        f"{primes[0]} to {primes[-1]}, are the primes in the window." if primes else
        "Every base prime has crossed out its multiples, and nothing is left: "
        "the window holds no prime.", on=primes))
    assert is_prime == segment(lo, hi)
    writes = sum(len(v) for v in by.values())
    return {"first": lo, "n": hi, "cols": 10, "base": base, "primes": primes,
            "writes": writes, "composites": len(by), "frames": frames}


def main(argv):
    if len(argv) != 2:
        sys.exit("usage: python3 -m cpmath.segmented_trace LO HI   (2 <= LO <= HI, "
                 "best at most 100 numbers below 1000)")
    lo, hi = int(argv[0]), int(argv[1])
    trace = segmented_trace(lo, hi)
    trace["command"] = f"python3 -m cpmath.segmented_trace {lo} {hi}"
    trace["ms"] = 3000
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
