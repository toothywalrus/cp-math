"""Print every number and output that lesson 18 shows.

    python3 -m cpmath.lesson18            # a few seconds
    python3 -m cpmath.lesson18 --time     # also the timings and memory
"""
import math
import platform
import random
import sys
import time
import tracemalloc
from itertools import permutations

from cpmath.binomial import Binomials, factorial_tables
from cpmath.factorial_trace import factorial_trace
from cpmath.inverse import inverses_upto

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


def tables_by_linear_inverses(n, p):
    """The other way, for the timing: the inverses of 1..n by lesson 13's
    linear table, then 1/k! = 1/(k-1)! * 1/k."""
    fact = [1] * (n + 1)
    for k in range(1, n + 1):
        fact[k] = fact[k - 1] * k % p
    inv = inverses_upto(n, p)
    inv_fact = [1] * (n + 1)
    for k in range(1, n + 1):
        inv_fact[k] = inv_fact[k - 1] * inv[k] % p
    return fact, inv_fact


def tables_by_powers(n, p):
    """The slow way, for the timing: one power per inverse factorial."""
    fact = [1] * (n + 1)
    for k in range(1, n + 1):
        fact[k] = fact[k - 1] * k % p
    return fact, [pow(f, p - 2, p) for f in fact]


def main(argv):
    print(sys.version.split()[0])

    section("opening")
    B = Binomials(10 ** 6, MOD)
    exact = math.comb(10 ** 6, 5 * 10 ** 5)
    d = int(exact.bit_length() * math.log10(2))      # within one of the digit count
    while 10 ** d <= exact:
        d += 1
    while 10 ** (d - 1) > exact:
        d -= 1
    print(f"C(10**6, 5 * 10**5) has {d} digits")
    print(f"math.comb(10**6, 5 * 10**5) % MOD = {exact % MOD}")
    print(f"Binomials(10**6, MOD).C(10**6, 5 * 10**5) = {B.C(10 ** 6, 5 * 10 ** 5)}")

    section("formula")
    word = "abcde"
    ordered = [s for s in permutations(word, 2)]
    unordered = {frozenset(s) for s in ordered}
    print(f"ordered pairs from 5 letters: {len(ordered)} = 5!/3!; sets: {len(unordered)} = "
          f"{len(ordered)} / 2!; math.comb(5, 2) = {math.comb(5, 2)}")

    section("tables")
    fact, inv = factorial_tables(6, 13)
    print(f"factorial_tables(6, 13) = {fact}, {inv}")
    print(f"k! * (1/k!) mod 13: {[f * i % 13 for f, i in zip(fact, inv)]}")
    t = factorial_trace(6, 13, 6, 2)
    print(f"figure: factorial_trace(6, 13, 6, 2): {len(t['frames'])} frames")
    print(f"all k! * (1/k!) == 1 mod MOD for k <= 10**6: "
          f"{all(f * i % MOD == 1 for f, i in zip(B.fact, B.inv_fact))}")

    section("queries")
    print(f"B.C(10, 3) = {B.C(10, 3)}, B.C(5, 7) = {B.C(5, 7)}, B.C(5, -1) = {B.C(5, -1)}, "
          f"B.P(10, 3) = {B.P(10, 3)}")
    print(f"B.multinomial([3, 2, 1]) = {B.multinomial([3, 2, 1])}; arrangements of 'banana': "
          f"{len(set(permutations('banana')))}")
    print(f"B.inverse(2) = {B.inverse(2)}, pow(2, -1, MOD) = {pow(2, -1, MOD)}")
    rng = random.Random(18)
    qs = [(n, rng.randint(0, n)) for n in (rng.randint(0, 3000) for _ in range(1000))]
    print(f"1000 random C(n, k) with n <= 3000 equal math.comb(n, k) % MOD: "
          f"{all(B.C(n, k) == math.comb(n, k) % MOD for n, k in qs)}")

    section("paths")
    N = 30
    ways = [[1] * (N + 1) for _ in range(N + 1)]        # ways[a][b]: paths to (a, b)
    for a in range(1, N + 1):
        for b in range(1, N + 1):
            ways[a][b] = ways[a - 1][b] + ways[a][b - 1]
    print(f"paths to (3, 2): {ways[3][2]} = C(5, 2) = {math.comb(5, 2)}; counted step by step for "
          f"every a, b <= {N}, equal to C(a + b, a): "
          f"{all(ways[a][b] == math.comb(a + b, a) for a in range(N + 1) for b in range(N + 1))}")
    print(f"paths to (10**5, 10**5) mod MOD: B.C(2 * 10**5, 10**5) = {B.C(2 * 10 ** 5, 10 ** 5)}")

    section("limits")
    p = 7
    f7 = math.factorial(7) % p
    print(f"7! % 7 = {f7}; pow(0, 7 - 2, 7) = {pow(0, p - 2, p)}")
    try:
        pow(0, -1, 7)
    except ValueError as e:
        print(f"pow(0, -1, 7) -> ValueError: {e}")
    try:
        factorial_tables(10, 7)
    except ValueError as e:
        print(f"factorial_tables(10, 7) -> ValueError: {e}")
    # the same loops without the check, to show what a table built past p gives
    fact = [1] * 11
    for k in range(1, 11):
        fact[k] = fact[k - 1] * k % p
    invf = [1] * 11
    invf[10] = pow(fact[10], p - 2, p)
    for k in range(10, 0, -1):
        invf[k - 1] = invf[k] * k % p
    print(f"built past p = 7 anyway: fact = {fact}")
    print(f"                       inv_fact = {invf}")
    for n, k in ((10, 3), (8, 1), (6, 2)):
        print(f"  C({n}, {k}): table {fact[n] * invf[k] * invf[n - k] % p}, true {math.comb(n, k) % p}")
    print(f"C(n, k) % 7 for n = 7..10, k = 0..n: {[[math.comb(n, k) % 7 for k in range(n + 1)] for n in range(7, 11)]}")

    if "--time" in argv:
        section(f"timings, best of 3 ({platform.machine()}, Python {sys.version.split()[0]})")
        N = 10 ** 6
        s, _ = best_of_3(lambda: factorial_tables(N, MOD))
        print(f"factorial_tables(10**6, MOD) (one power, then downward): {s:.3f} s")
        s, _ = best_of_3(lambda: tables_by_linear_inverses(N, MOD))
        print(f"the same through lesson 13's inverses_upto: {s:.3f} s")
        s, _ = best_of_3(lambda: tables_by_powers(10 ** 5, MOD))
        print(f"one pow per inverse factorial, n = 10**5: {s:.3f} s")
        rng = random.Random(1018)
        qs = [(n, rng.randint(0, n)) for n in (rng.randint(0, N) for _ in range(10 ** 5))]
        s, _ = best_of_3(lambda: [B.C(n, k) for n, k in qs])
        print(f"10**5 random B.C(n, k), n <= 10**6: {s:.3f} s")
        s, _ = best_of_3(lambda: math.comb(10 ** 6, 5 * 10 ** 5) % MOD)
        print(f"one math.comb(10**6, 5 * 10**5) % MOD: {s:.3f} s")
        tracemalloc.start()
        tables = factorial_tables(N, MOD)
        cur, _ = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        print(f"memory of the two tables for n = 10**6 (tracemalloc): {cur / 2 ** 20:.0f} MiB")
        del tables

    section("C++ check")
    n, k = 10 ** 7, 5 * 10 ** 6
    r = kf = 1
    for i in range(k):
        r = r * (n - i) % MOD
        kf = kf * (i + 1) % MOD
    r = r * pow(kf, -1, MOD) % MOD
    print(f"C(10**7, 5 * 10**6) mod MOD = {r} (n (n-1) ... (n-k+1) / k!)")
    print(f"13! % MOD = {math.factorial(13) % MOD}")

    section("exercises")
    print("1.", factorial_tables(6, 7))
    print("2.", [(p, math.factorial(p - 1) % p) for p in (2, 3, 5, 7, 11, 13)])
    print("3.", [math.comb(12, k) % 13 for k in range(13)])
    print("4.", Binomials(10, MOD).multinomial([1, 2, 2, 3, 1, 1]), len(set(permutations("bookkeeper"))))
    print("5.", math.comb(10, 3), math.comb(10, 3) % 7)


if __name__ == "__main__":
    main(sys.argv[1:])
