"""Write the trace of the lesson-22 figure: Moebius inversion in place, for
the blog's nt-sieve widget.

    python3 -m cpmath.mobius_trace 20 > invert-20.json

Argument: the last number N. The figure starts from g(n) = n, which is the
sum of phi(d) over the divisors d of n (lesson 14), and takes f(d) out of
every larger multiple of d, for d = 1, 2, ..., as invert_divisor_sums does.
What is left is phi.
"""
import json
import sys

from cpmath.mobius import invert_divisor_sums
from cpmath.totient import phi


def mobius_trace(N):
    f = list(range(N + 1))
    frames = []

    def frame(caption, new=(), on=()):
        frames.append({"caption": caption, "new": list(new), "on": list(on),
                       "labels": {str(x): str(f[x]) for x in range(1, N + 1)}})

    frame(f"g(n) = n under each number. It is the sum of f(d) over the divisors d of n, "
          f"and f is what we want. The only divisor of 1 is 1, so f(1) = 1 is already right.", on=[1])
    for d in range(1, N // 2 + 1):
        hit = list(range(2 * d, N + 1, d))
        for m in hit:
            f[m] -= f[d]
        which = (f"{hit[0]}" if len(hit) == 1 else
                 ", ".join(map(str, hit[:3])) + (", …" if len(hit) > 3 else "") if len(hit) > 2 else
                 f"{hit[0]} and {hit[1]}")
        frame(f"f({d}) = {f[d]} is final. Take it out of the larger multiples of {d}: {which}."
              + (f" Now f({d + 1}) = {f[d + 1]} is final too." if d + 1 <= N else ""), new=hit, on=[d])
    assert f == invert_divisor_sums(list(range(N + 1)))
    assert f[1:] == [phi(n) for n in range(1, N + 1)]
    frame(f"No number above {N // 2} has another multiple up to {N}, so every value is final. "
          f"They are Euler's φ: the sum of φ(d) over the divisors of n is n.", on=range(1, N + 1))
    return {"n": N, "cols": 10, "frames": frames, "f": f[1:]}


def main(argv):
    if len(argv) != 1:
        sys.exit("usage: python3 -m cpmath.mobius_trace N")
    trace = mobius_trace(int(argv[0]))
    trace["command"] = "python3 -m cpmath.mobius_trace " + argv[0]
    trace["ms"] = 3000
    json.dump(trace, sys.stdout, separators=(",", ":"), ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
