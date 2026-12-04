"""Write the trace of the lesson-6 figure: the linear sieve on 1..n, one
frame per value of i that writes something.

    python3 -m cpmath.linear_sieve_trace 50 > linear-50.json

The JSON is for the blog's nt-sieve widget. Each composite is labelled
"i·p" when it is written, so the figure shows that it is written once. The
loop is the one of cpmath.linear_sieve.linear_sieve, and the trace checks
that it ends with the same lp table.
"""
import json
import sys

from cpmath.linear_sieve import linear_sieve


def linear_sieve_trace(n):
    if n < 4:
        raise ValueError("need n >= 4")
    lp = [0] * (n + 1)
    primes = []
    labels = {}
    written = []
    frames = [{"caption": f"Write down 1 to {n}. The outer loop takes i = 2, 3, ..., {n}; for each i "
                          f"it writes i·p for the primes p found so far, up to lp(i), the smallest "
                          f"prime factor of i.",
               "dim": [1], "crossed": [], "new": [], "on": [], "labels": {}}]
    times = {}
    for i in range(2, n + 1):
        found = lp[i] == 0
        if found:
            lp[i] = i
            primes.append(i)
        new = []
        stop = None
        for p in primes:
            if p > lp[i]:
                stop = f"{p} > lp({i}) = {lp[i]}"
                break
            if i * p > n:
                stop = f"{i}·{p} = {i * p} > {n}"
                break
            lp[i * p] = p
            new.append(i * p)
            labels[str(i * p)] = f"{i}·{p}"
            times[i * p] = times.get(i * p, 0) + 1
        if stop is None:
            stop = f"{i} = lp({i}) is the last prime in the list"
        if not new:
            continue                       # from here on, i·2 > n: nothing is written
        written += new
        head = (f"i = {i}: nothing wrote it, so it is prime; primes so far: "
                f"{', '.join(map(str, primes))}." if found else
                f"i = {i} = {lp[i]}·{i // lp[i]}, so lp({i}) = {lp[i]}.")
        if len(new) == 1:
            writes = f"{i}·2 = {2 * i} with lp = 2"
        else:
            parts = [f"{i}·{q} = {i * q}" for q in primes[:len(new)]]
            writes = ", ".join(parts[:-1]) + " and " + parts[-1] + ", each with lp = its p"
        frames.append({"caption": f"{head} Write {writes}. Stop: {stop}.",
                       "dim": [1], "crossed": sorted(written), "new": new, "on": [i],
                       "labels": dict(labels)})
    rest = [m for m in range(n // 2 + 1, n + 1) if lp[m] == m]
    frames.append({"caption": f"From i = {n // 2 + 1} on, i·2 > {n}, so nothing more is written; "
                              f"the i that nothing wrote are prime ({', '.join(map(str, rest))} among them). "
                              f"Each of the {len(written)} composites was written once.",
                   "dim": [1], "crossed": sorted(written), "new": [], "on": primes,
                   "labels": dict(labels)})
    assert lp == linear_sieve(n)[0]
    assert all(t == 1 for t in times.values())
    return {"n": n, "cols": 10, "primes": primes, "writes": len(written), "frames": frames}


def main(argv):
    if len(argv) != 1:
        sys.exit("usage: python3 -m cpmath.linear_sieve_trace N   (4 <= N, best at most 100)")
    n = int(argv[0])
    trace = linear_sieve_trace(n)
    trace["command"] = f"python3 -m cpmath.linear_sieve_trace {n}"
    trace["ms"] = 3000
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
