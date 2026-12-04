"""Write the trace of the lesson-5 figure: the sieve of Eratosthenes on
1..n, one frame per value of p the outer loop takes.

    python3 -m cpmath.sieve_trace 60 > sieve-60.json

The JSON is for the blog's nt-sieve widget: a grid of 1..n in rows of 10,
with per frame the numbers crossed out so far, those crossed in this frame
(new), the current p (on), and under each crossed number the primes that
crossed it. The loop is the one of cpmath.sieve.sieve, and the trace checks
that it ends with the same table.
"""
import json
import sys

from cpmath.sieve import sieve


def sieve_trace(n):
    if n < 4:
        raise ValueError("need n >= 4")
    is_prime = [i >= 2 for i in range(n + 1)]
    by = {}                       # m -> the primes that crossed it out
    frames = []

    def frame(caption, on=(), new=()):
        return {"caption": caption,
                "dim": [1],
                "crossed": sorted(by),
                "new": sorted(new),
                "on": list(on),
                "labels": {str(m): " ".join(map(str, ps)) for m, ps in sorted(by.items())}}

    frames.append(frame(f"Write down 1 to {n}. 1 is neither prime nor composite; "
                        f"the sieve starts at p = 2."))
    p = 2
    while p * p <= n:
        if is_prime[p]:
            ms = list(range(p * p, n + 1, p))
            again = [m for m in ms if m in by]
            for m in ms:
                is_prime[m] = False
                by.setdefault(m, []).append(p)
            cap = (f"p = {p} is not crossed out, so it is prime. {p}·{p} = {p * p} <= {n}: "
                   f"cross out {', '.join(map(str, ms[:3]))}{', ...' if len(ms) > 3 else ''}"
                   f"{f' up to {ms[-1]}' if len(ms) > 3 else ''}: {len(ms)} "
                   f"write{'s' if len(ms) > 1 else ''}.")
            if p == 3:
                cap += " 3·2 is not written: it has the prime factor 2 and is crossed already."
            elif p > 3:
                cap += (f" {p}·2 to {p}·{p - 1} are not written: each has a prime factor below {p}"
                        f" and is crossed already.")
            if again:
                cap += (f" {len(again)} of the {len(ms)} {'was' if len(again) == 1 else 'were'}"
                        f" crossed already ({', '.join(map(str, again[:4]))}"
                        f"{', ...' if len(again) > 4 else ''}).")
            frames.append(frame(cap, on=[p], new=ms))
        else:
            q = by[p][0]
            frames.append(frame(f"p = {p} is crossed out: it is a multiple of {q}, so its "
                                f"multiples are multiples of {q} and crossed already. Skip it.",
                                on=[p]))
        p += 1
    primes = [m for m in range(n + 1) if is_prime[m]]
    frames.append(frame(f"p = {p}: {p}·{p} = {p * p} > {n}, so the loop stops. The "
                        f"{len(primes)} numbers never crossed out are the primes up to {n}.",
                        on=primes))
    assert is_prime == sieve(n)
    writes = sum(len(v) for v in by.values())
    return {"n": n, "cols": 10, "primes": primes, "writes": writes,
            "composites": len(by), "frames": frames}


def main(argv):
    if len(argv) != 1:
        sys.exit("usage: python3 -m cpmath.sieve_trace N   (4 <= N, best at most 100)")
    n = int(argv[0])
    trace = sieve_trace(n)
    trace["command"] = f"python3 -m cpmath.sieve_trace {n}"
    trace["ms"] = 3000
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
