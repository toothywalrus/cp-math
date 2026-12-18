"""Write the trace of the lesson-21 figure: inclusion-exclusion over the
primes of n, number by number, for the blog's nt-sieve widget.

    python3 -m cpmath.inclusion_exclusion_trace 40 2 3 5 > coprime-40-2-3-5.json

Arguments: the last number N and the primes. Under each number stands how
often it has been counted so far: 1 for every number at the start, then one
frame per subset of the primes subtracts or adds 1 at each multiple of the
subset's product. At the end a number coprime to the product of the primes
stands at 1 and every other at 0.
"""
import json
import math
import sys
from itertools import combinations


def inclusion_exclusion_trace(N, primes):
    net = {x: 1 for x in range(1, N + 1)}
    total = N
    frames = []

    def frame(caption, new=(), crossed=()):
        frames.append({"caption": caption, "new": list(new), "crossed": list(crossed),
                       "labels": {str(x): str(v).replace("-", "−") for x, v in net.items()}})

    frame(f"Count every number from 1 to {N} once. The small number under each is how often it has "
          f"been counted so far. Total {total}.")
    for size in range(1, len(primes) + 1):
        for subset in combinations(primes, size):
            d = math.prod(subset)
            sign = -1 if size % 2 else 1
            hit = list(range(d, N + 1, d))
            for x in hit:
                net[x] += sign
            total += sign * len(hit)
            assert total == sum(net.values())
            what = (f"multiples of {d}" if size == 1 else
                    f"multiples of {' · '.join(map(str, subset))} = {d}")
            if len(hit) == 1:
                what = "only " + what.replace("multiples", "multiple")
            else:
                what = f"{len(hit)} {what}"
            verb = "Subtract" if sign < 0 else "Add back"
            shown = str(total).replace("-", "−")
            caption = f"{verb} the {what}: {'−1' if sign < 0 else '+1'} under each. Total {shown}."
            frame(caption, new=hit)
    coprime = [x for x in net if math.gcd(x, math.prod(primes)) == 1]
    assert all(v == (x in coprime) for x, v in net.items()) and total == len(coprime)
    frame(f"Every multiple of {', '.join(map(str, primes[:-1]))} or {primes[-1]} has come to 0, however "
          f"many of them divide it, and the other {total} numbers are still counted once.",
          new=coprime, crossed=[x for x in net if x not in coprime])
    return {"n": N, "cols": 10, "frames": frames, "total": total}


def main(argv):
    if len(argv) < 3:
        sys.exit("usage: python3 -m cpmath.inclusion_exclusion_trace N P P [P ...]")
    N, *primes = map(int, argv)
    trace = inclusion_exclusion_trace(N, primes)
    trace["command"] = "python3 -m cpmath.inclusion_exclusion_trace " + " ".join(argv)
    trace["ms"] = 3000
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
