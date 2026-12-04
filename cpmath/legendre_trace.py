"""Write the trace of the lesson-10 figure: Legendre's formula on 1..n for
one or more primes, one frame per power of each prime.

    python3 -m cpmath.legendre_trace 50 2 5 > legendre-50.json

The JSON is for the blog's nt-sieve widget. For the prime p and the power
q = p**k, the multiples of q gain one more factor p; the label under m is
the power of p found in m so far, as "p^j". The total for p is checked
against cpmath.factorial_primes.legendre.
"""
import json
import sys

from cpmath.factorial_primes import legendre


def legendre_trace(n, primes):
    if n < 2 or not primes:
        raise ValueError("need n >= 2 and at least one prime")
    frames = []
    totals = {}
    for p in primes:
        found = {}                      # m -> the j with p**j | m found so far
        frames.append({"caption": f"The exponent of {p} in {n}! is the number of factors {p} "
                                  f"in 1 · 2 · ... · {n}: count them one power of {p} at a time.",
                       "new": [], "on": [], "labels": {}})
        q, total, terms = p, 0, []
        while q <= n:
            ms = list(range(q, n + 1, q))
            for m in ms:
                found[m] = found.get(m, 0) + 1
            total += len(ms)
            terms.append(len(ms))
            k = len(terms)
            shown = ", ".join(map(str, ms[:4])) + (", ..." if len(ms) > 4 else "")
            who = (f"its only multiple up to {n}, {ms[0]}, holds" if len(ms) == 1 else
                   f"its multiples {shown} each hold")
            count = (f"{total}" if len(terms) == 1 else f"{' + '.join(map(str, terms))} = {total}")
            frames.append({
                "caption": (f"{p}^{k} = {q}: {who} one more factor {p}. "
                            f"{n} // {q} = {len(ms)}, so the count is {count}."),
                "new": ms, "on": [],
                "labels": {str(m): f"{p}^{j}" for m, j in found.items()}})
            q *= p
        assert total == legendre(n, p)
        totals[p] = total
        frames.append({"caption": f"{p}^{len(terms) + 1} = {q} > {n}, so no more terms: "
                                  f"{p}^{total} is the largest power of {p} dividing {n}!.",
                       "new": [], "on": [],
                       "labels": {str(m): f"{p}^{j}" for m, j in found.items()}})
    if set(totals) == {2, 5}:
        frames[-1]["caption"] += (f" With {totals[2]} factors 2 and {totals[5]} factors 5, "
                                  f"{n}! ends in {min(totals.values())} zeros.")
    return {"n": n, "cols": 10, "totals": {str(p): e for p, e in totals.items()}, "frames": frames}


def main(argv):
    if len(argv) < 2:
        sys.exit("usage: python3 -m cpmath.legendre_trace N P [P ...]   (best N at most 100)")
    n, primes = int(argv[0]), [int(a) for a in argv[1:]]
    trace = legendre_trace(n, primes)
    trace["command"] = "python3 -m cpmath.legendre_trace " + " ".join(argv)
    trace["ms"] = 3000
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
