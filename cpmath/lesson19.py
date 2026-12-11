"""Print every number and output that lesson 19 shows.

    python3 -m cpmath.lesson19            # a few seconds
    python3 -m cpmath.lesson19 --time     # also the timings
"""
import math
import platform
import sys
import time
from itertools import product

from cpmath.binomial import Binomials
from cpmath.pascal import (catalan, catalan_mod_prime, catalan_table, pascal_row, pascal_rows,
                           stars_and_bars)
from cpmath.pascal_trace import pascal_trace
from cpmath.trial_division import factorize

MOD = 10 ** 9 + 7


def section(title):
    print(f"\n== {title}")


def best_of_3(f):
    best = None
    for _ in range(3):
        t0 = time.perf_counter()
        out = f()
        s = time.perf_counter() - t0
        best = s if best is None else min(best, s)
    return best, out


def main(argv):
    print(sys.version.split()[0])

    section("opening")
    print(f"C(4, 2) = {math.comb(4, 2)}; mod 12: 4! % 12 = {math.factorial(4) % 12}, "
          f"2! = 2, gcd(2, 12) = {math.gcd(2, 12)}")
    try:
        pow(2, -1, 12)
    except ValueError as e:
        print(f"pow(2, -1, 12) -> ValueError: {e}")
    f = [math.factorial(k) % 12 for k in range(5)]
    print(f"Fermat's power used anyway: 4! * (2!^(12-2))^2 % 12 = {f[4] * pow(f[2], 10, 12) ** 2 % 12}")
    print(f"pascal_rows(4, 12)[4] = {pascal_rows(4, 12)[4]}")

    section("invertible factorials")
    for m in (12, 35, 10 ** 9 + 6, 10 ** 9):
        inv = [k for k in range(12) if math.gcd(math.factorial(k), m) == 1]
        print(f"m = {m} = {' * '.join(f'{p}^{e}' if e > 1 else str(p) for p, e in factorize(m))}: "
              f"k! coprime to m for k in 0..11: {inv}")

    section("figure")
    t = pascal_trace(9, 6)
    print(f"figure: pascal_trace(9, 6): {len(t['frames'])} frames")
    for i, r in enumerate(pascal_rows(9, 6)):
        print(f"row {i} mod 6: {r}")

    section("one row")
    n = 1000
    r = pascal_row(n, 10 ** 9)
    print(f"pascal_row(1000, 10**9)[500] = {r[500]}, math.comb(1000, 500) % 10**9 = "
          f"{math.comb(1000, 500) % 10 ** 9}")
    e = pascal_row(n, MOD - 1)[500]
    print(f"2^C(1000, 500) mod p: exponent mod p - 1 = {e}; pow(2, {e}, p) = {pow(2, e, MOD)}; "
          f"pow(2, math.comb(1000, 500), p) = {pow(2, math.comb(1000, 500), MOD)}")

    section("stars and bars")
    sols = [xs for xs in product(range(6), repeat=3) if sum(xs) == 5]
    print(f"x1 + x2 + x3 = 5, x_i >= 0: {len(sols)} solutions, stars_and_bars(5, 3) = "
          f"{stars_and_bars(5, 3)} = C(7, 2)")
    print(f"  first few: {sols[:6]}")
    print(f"  (1, 3, 1) as stars and bars: {'|'.join('*' * x for x in (1, 3, 1))}")
    pos = [xs for xs in product(range(1, 6), repeat=3) if sum(xs) == 5]
    print(f"x1 + x2 + x3 = 5, x_i >= 1: {len(pos)} solutions = C(4, 2) = {math.comb(4, 2)}")
    seqs = [xs for xs in product(range(1, 4), repeat=4) if list(xs) == sorted(xs)]
    print(f"non-decreasing sequences of length 4 from 1..3: {len(seqs)} = stars_and_bars(4, 3) = "
          f"{stars_and_bars(4, 3)}")

    section("catalan")
    print(f"catalan(n), n = 0..10: {[catalan(n) for n in range(11)]}")
    strings = ["".join(s) for s in product("()", repeat=6)]
    good = [s for s in strings if all(s[:i].count("(") >= s[:i].count(")") for i in range(7))
            and s.count("(") == 3]
    print(f"balanced strings with 3 pairs: {good}")
    paths = [s for s in product((1, -1), repeat=6) if sum(s) == 0]
    def dips(s):
        h = 0
        for x in s:
            h += x
            if h < 0:
                return True
        return False
    bad = [s for s in paths if dips(s)]
    print(f"paths with 3 up and 3 down steps: {len(paths)} = C(6, 3); going below 0: {len(bad)} = "
          f"C(6, 4) = {math.comb(6, 4)}; the rest: {len(paths) - len(bad)}")
    ex = (1, -1, -1, 1, -1, 1)
    h, first = 0, None
    for i, x in enumerate(ex):
        h += x
        if h == -1 and first is None:
            first = i
    refl = ex[:first + 1] + tuple(-x for x in ex[first + 1:])
    def show(s):
        return "".join("U" if x == 1 else "D" for x in s)
    print(f"reflection: {show(ex)} first reaches -1 after step {first + 1}; flipping the rest gives "
          f"{show(refl)}, {refl.count(1)} U and {refl.count(-1)} D, ending at {sum(refl)}")
    print(f"recurrence: catalan(6) = {sum(catalan(j) * catalan(5 - j) for j in range(6))} = "
          f"sum of catalan(j) * catalan(5 - j) = {catalan(6)}")
    print(f"catalan_table(12, 12) = {catalan_table(12, 12)}")
    print(f"catalan(n) % 12, n = 0..12: {[catalan(n) % 12 for n in range(13)]}")
    print(f"C(10, 5) % 12 = {math.comb(10, 5) % 12}, n + 1 = 6, gcd(6, 12) = {math.gcd(6, 12)}; "
          f"catalan(5) = {catalan(5)}, % 12 = {catalan(5) % 12}")
    print(f"catalan_mod_prime(10**5, MOD) = {catalan_mod_prime(10 ** 5, MOD)}")
    B = Binomials(2 * 10 ** 5 + 1, MOD)
    print(f"C(2n, n) * inverse(n + 1) for n = 10**5: {B.C(2 * 10 ** 5, 10 ** 5) * B.inverse(10 ** 5 + 1) % MOD}")

    section("C++ check")
    print(f"math.comb(5000, 2500) % 10**9 = {math.comb(5000, 2500) % 10 ** 9}")
    print(f"catalan(35) = {catalan(35)}, catalan(36) = {catalan(36)}, 2**63 - 1 = {2 ** 63 - 1}")

    if "--time" in argv:
        section(f"timings, best of 3 ({platform.machine()}, Python {sys.version.split()[0]})")
        for n in (1000, 2000, 4000):
            s, _ = best_of_3(lambda: pascal_row(n, 10 ** 9))
            print(f"pascal_row({n}, 10**9): {s:.3f} s")
        s, _ = best_of_3(lambda: catalan_table(2000, 10 ** 9))
        print(f"catalan_table(2000, 10**9): {s:.3f} s")
        s, _ = best_of_3(lambda: catalan_mod_prime(10 ** 6, MOD))
        print(f"catalan_mod_prime(10**6, MOD): {s:.3f} s")

    section("exercises")
    print("1.", pascal_row(10, 12), math.comb(10, 4) % 12)
    print("2.", stars_and_bars(10, 3), stars_and_bars(7, 3))
    print("3.", stars_and_bars(4, 6))
    print("4.", all(sum(math.comb(i, r) for i in range(r, n + 1)) == math.comb(n + 1, r + 1)
                    for n in range(30) for r in range(n + 1)))
    print("5.", catalan(5), catalan(4))


if __name__ == "__main__":
    main(sys.argv[1:])
