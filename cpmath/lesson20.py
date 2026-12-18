"""Print every number and output that lesson 20 shows.

    python3 -m cpmath.lesson20            # a few seconds
    python3 -m cpmath.lesson20 --time     # also the timings
"""
import math
import platform
import random
import sys
import time

from cpmath.binomial import Binomials
from cpmath.factorial_primes import carries
from cpmath.lucas import (Lucas, base_digits, binomial_falling, binomial_lucas, binomial_squarefree,
                          nonzero_in_row)
from cpmath.lucas_trace import lucas_trace
from cpmath.pascal import pascal_rows

MOD = 10 ** 9 + 7
P = 1000003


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


def split_mix(seed):
    """The generator demos/lucas.cpp uses, to check its sum."""
    mask = 2 ** 64 - 1
    while True:
        seed = (seed + 0x9E3779B97F4A7C15) & mask
        z = seed
        z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9 & mask
        z = (z ^ (z >> 27)) * 0x94D049BB133111EB & mask
        yield z ^ (z >> 31)


def digits(n, p):
    return base_digits(n, p)[::-1]


def by_digits(n, k, m):
    """The digit product in base m, whether or not m is prime."""
    r = 1
    while k:
        r = r * math.comb(n % m, k % m) % m
        n, k = n // m, k // m
    return r


def main(argv):
    print(sys.version.split()[0])
    L7, LP = Lucas(7), Lucas(P)

    section("opening")
    n, k = 10 ** 18, 5 * 10 ** 17
    x = k / n
    size = -(x * math.log10(x) + (1 - x) * math.log10(1 - x)) * n
    print(f"C(10**18, 5 * 10**17) has about {size:.2e} digits")
    print(f"Lucas(1000003).C(10**18, 5 * 10**17) = {LP.C(n, k)}")
    print(f"digits in base 1000003: {digits(n, P)} and {digits(k, P)}")

    section("the rows of lesson 18")
    rows = pascal_rows(10, 7)
    for i in range(7, 11):
        print(f"row {i:2d} = {digits(i, 7)} in base 7: {rows[i]}")
    print(f"C(10, 3) mod 7: digits {digits(10, 7)} and {digits(3, 7)}; C(1, 0) * C(3, 3) = 1; "
          f"Lucas(7).C(10, 3) = {L7.C(10, 3)}, math.comb(10, 3) % 7 = {math.comb(10, 3) % 7}")

    section("freshman's dream")
    print(f"C(7, i) for i = 0..7: {[math.comb(7, i) for i in range(8)]}")
    print(f"C(6, i) for i = 0..6: {[math.comb(6, i) for i in range(7)]}; mod 6: "
          f"{[math.comb(6, i) % 6 for i in range(7)]}")

    section("figure")
    t = lucas_trace(7, 2026, [505, 508])
    print(f"lucas_trace(7, 2026, [505, 508]): {len(t['frames'])} frames, results {t['results']}")
    for k in (505, 508):
        print(f"C(2026, {k}): digits {digits(2026, 7)} and {digits(k, 7)}; Lucas(7).C = {L7.C(2026, k)}, "
              f"math.comb % 7 = {math.comb(2026, k) % 7}, carries(k, n - k) = {carries(k, 2026 - k, 7)}")

    section("mod 2")
    for i, row in enumerate(pascal_rows(15, 2)):
        print("".join("# " if x else ". " for x in row).rstrip())
    print(f"row 13 = {13:b}: odd at k = {[k for k in range(14) if math.comb(13, k) % 2]}; "
          f"nonzero_in_row(13, 2) = {nonzero_in_row(13, 2)}")
    print(f"row 2026 mod 7, digits {digits(2026, 7)}: nonzero_in_row(2026, 7) = {nonzero_in_row(2026, 7)} "
          f"of {2027} entries; counted: {sum(math.comb(2026, k) % 7 != 0 for k in range(2027))}")

    section("large p, small k")
    n = 10 ** 18
    print(f"10**18 % MOD = {n % MOD}, 10**18 // MOD = {n // MOD}")
    print(f"binomial_lucas(10**18, 5, MOD) = {binomial_lucas(n, 5, MOD)}")
    print(f"binomial_falling(10**18 % MOD, 5, MOD) = {binomial_falling(n % MOD, 5, MOD)}")
    print(f"math.comb(10**18, 5) % MOD = {math.comb(n, 5) % MOD}")

    section("composite moduli")
    print(f"C(4, 2) = {math.comb(4, 2)}, mod 4 = {math.comb(4, 2) % 4}; digits in base 4: {digits(4, 4)} "
          f"and {digits(2, 4)}; C(1, 0) * C(0, 2) = {by_digits(4, 2, 4)}")
    wrong = {m: next((n, k) for n in range(100) for k in range(n + 1)
                     if by_digits(n, k, m) != math.comb(n, k) % m) for m in (4, 6, 8, 9, 10)}
    print(f"first (n, k) where the digit product is wrong: {wrong}")
    a, b = 10 ** 18 + 12345, 4145
    r2, r5 = Lucas(2).C(a, b), Lucas(5).C(a, b)
    print(f"C(10**18 + 12345, 4145): mod 2 = {r2}, mod 5 = {r5}; "
          f"binomial_squarefree(10**18 + 12345, 4145, 10) = {binomial_squarefree(a, b, 10)}; "
          f"math.comb(10**18 + 12345, 4145) % 10 = {math.comb(a, b) % 10}")
    try:
        binomial_squarefree(5, 2, 12)
    except ValueError as e:
        print(f"binomial_squarefree(5, 2, 12) -> ValueError: {e}")

    section("C++ check")
    gen = split_mix(20)
    total = zeros = 0
    for _ in range(100000):
        n = next(gen) % 10 ** 18
        c = LP.C(n, next(gen) % (n + 1))
        total += c
        zeros += c == 0
    print(f"100000 queries of demos/lucas.cpp in Python: sum {total}, zeros {zeros}")

    if "--time" in argv:
        section(f"timings, best of 3 ({platform.machine()}, Python {sys.version.split()[0]})")
        s, _ = best_of_3(lambda: Lucas(P))
        print(f"Lucas(1000003): {s:.3f} s")
        rng = random.Random(1)
        qs = []
        for _ in range(100000):
            n = rng.randrange(10 ** 18)
            qs.append((n, rng.randint(0, n)))
        s, _ = best_of_3(lambda: [LP.C(n, k) for n, k in qs])
        print(f"100000 queries mod 1000003, n < 10**18: {s:.3f} s")
        s, _ = best_of_3(lambda: [L7.C(n, k) for n, k in qs])
        print(f"100000 queries mod 7, n < 10**18: {s:.3f} s")
        B = Binomials(10 ** 6, MOD)
        s, _ = best_of_3(lambda: [B.C(n % 10 ** 6, k % 10 ** 6) for n, k in qs])
        print(f"100000 table lookups of lesson 18: {s:.3f} s")

    section("exercises")
    for k in (50, 37):
        print("1.", k, digits(100, 5), digits(k, 5), Lucas(5).C(100, k), math.comb(100, k) % 5)
    print("2.", f"{100:b}", nonzero_in_row(100, 2), 101 - nonzero_in_row(100, 2))
    print("3.", [n for n in range(1, 130) if nonzero_in_row(n, 5) == n + 1])
    print("4.", math.comb(35, 14) % 7, math.comb(5, 2) % 7)
    print("5.", digits(50, 3), digits(20, 3), digits(50, 5), digits(20, 5), Lucas(3).C(50, 20),
          Lucas(5).C(50, 20), binomial_squarefree(50, 20, 15), math.comb(50, 20) % 15)


if __name__ == "__main__":
    main(sys.argv[1:])
