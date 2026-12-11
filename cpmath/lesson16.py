"""Print every number and output that lesson 16 shows.

    python3 -m cpmath.lesson16            # a second or two
    python3 -m cpmath.lesson16 --time     # also the timings
"""
import math
import platform
import random
import sys
import time

from cpmath.crt import crt, crt_consistent, crt_coprime, crt_pair
from cpmath.crt_trace import crt_trace
from cpmath.inverse import inverse
from cpmath.sieve import primes_up_to


def section(title):
    print(f"\n== {title}")


def main(argv):
    print(sys.version.split()[0])

    section("opening")
    print(f"x < 300 with x % 3 == 2, x % 5 == 3, x % 7 == 2: "
          f"{[x for x in range(300) if x % 3 == 2 and x % 5 == 3 and x % 7 == 2]}")
    print(f"crt([2, 3, 2], [3, 5, 7]) = {crt([2, 3, 2], [3, 5, 7])}")

    section("remainder map")
    print(f"k = 0..19 -> (k % 4, k % 5): {[(k % 4, k % 5) for k in range(20)]}")
    print(f"crt_pair(3, 4, 2, 5) = {crt_pair(3, 4, 2, 5)}")
    print(f"every pair back to its k: "
          f"{all(crt_pair(k % 4, 4, k % 5, 5) == (k, 20) for k in range(20))}")

    section("formula")
    M = 105
    for a, m in ((2, 3), (3, 5), (2, 7)):
        Mi = M // m
        y = inverse(Mi, m)
        print(f"m = {m}: M_i = {Mi}, M_i^-1 mod {m} = {y}, term {a} * {Mi} * {y} = {a * Mi * y}")
    print(f"sum = {2 * 35 * 2 + 3 * 21 * 1 + 2 * 15 * 1}, mod 105 = {(2 * 35 * 2 + 3 * 21 * 1 + 2 * 15 * 1) % 105}; "
          f"crt_coprime([2, 3, 2], [3, 5, 7]) = {crt_coprime([2, 3, 2], [3, 5, 7])}")

    section("non-coprime")
    for args in ((3, 4, 5, 6), (3, 4, 4, 6), (2, 6, 8, 10), (0, 6, 0, 10)):
        a1, m1, a2, m2 = args
        brute = [x for x in range(m1 * m2) if x % m1 == a1 % m1 and x % m2 == a2 % m2]
        print(f"crt_pair{args} = {crt_pair(*args)}; x < {m1 * m2} by search: {brute}")
    t = crt_trace([2, 3, 2, 5], [3, 5, 7, 6])
    print(f"figure: crt_trace(2:3 3:5 2:7 5:6): {len(t['frames'])} frames, result {t['result']}")

    section("pairwise")
    for res, mod in (([3, 5, 2], [4, 6, 9]), ([1, 2, 3], [4, 6, 9]), ([3, 5, 1], [4, 6, 9])):
        print(f"crt({res}, {mod}) = {crt(res, mod)}, crt_consistent: {crt_consistent(res, mod)}")
    print(f"lcm(4, 6, 9) = {math.lcm(4, 6, 9)}")

    section("C++ check")
    x = 123456789012345678
    for mods in ((999983, 999979, 999961), (1000003, 999999999989)):
        print(f"crt of x % m for m in {mods}: {crt([x % m for m in mods], list(mods))}")
    print(f"crt_pair(3, 4, 4, 6) = {crt_pair(3, 4, 4, 6)}")

    if "--time" in argv:
        section(f"timings, best of 3 ({platform.machine()}, Python {sys.version.split()[0]})")
        rng = random.Random(16)
        big = [p for p in primes_up_to(2 * 10 ** 5) if p > 10 ** 5]
        systems = []
        for _ in range(10 ** 4):
            mods = rng.sample(big, 8)
            systems.append(([rng.randrange(m) for m in mods], mods))
        for name, f in (("crt (merging)", crt), ("crt_coprime (formula)", crt_coprime)):
            best = None
            for _ in range(3):
                t0 = time.perf_counter()
                for r, m in systems:
                    f(r, m)
                s = time.perf_counter() - t0
                best = s if best is None else min(best, s)
            print(f"{name}, 10**4 systems of 8 primes between 10**5 and 2 * 10**5: {best:.3f} s")
        print(f"same results: {all(crt(r, m) == crt_coprime(r, m) for r, m in systems)}")

    section("exercises")
    print("1.", crt([1, 2, 3], [4, 9, 25]))
    print("2.", crt([3, 8], [10, 15]))
    print("3.", crt([1, 2], [6, 10]), (1 - 2) % math.gcd(6, 10))
    print("4.", crt([1, 1, 1, 1, 1, 0], [2, 3, 4, 5, 6, 7]),
          [x for x in range(1, 1000) if all(x % k == 1 for k in range(2, 7)) and x % 7 == 0][:3])
    print("5.", [x for x in range(15) if x * x % 15 == 1],
          sorted(crt([s, t], [3, 5])[0] for s in (1, 2) for t in (1, 4)))


if __name__ == "__main__":
    main(sys.argv[1:])
