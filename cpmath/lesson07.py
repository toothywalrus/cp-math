"""Print every number and output that lesson 7 shows.

    python3 -m cpmath.lesson07            # a few seconds
    python3 -m cpmath.lesson07 --time     # also the timings (about 30 s more)
"""
import platform
import random
import sys
import time

from cpmath.linear_sieve import linear_sieve
from cpmath.spf import (count_divisors_spf, distinct_primes_spf, factorize_spf,
                        spf_sieve, spf_table)
from cpmath.spf_trace import spf_trace
from cpmath.trial_division import count_trial_divisions, factorize


def section(title):
    print(f"\n== {title}")


def once(f, *args):
    t0 = time.perf_counter()
    r = f(*args)
    return r, time.perf_counter() - t0


def factor_all(n, spf):
    return [factorize_spf(x, spf) for x in range(1, n + 1)]


def factor_all_trial(n):
    return [factorize(x) for x in range(1, n + 1)]


def omega_big(x, spf):
    """Omega(x): prime factors counted with multiplicity = divisions."""
    return sum(e for _, e in factorize_spf(x, spf))


def main(argv):
    print(sys.version.split()[0])

    section("table")
    print("spf_sieve(30)[2:] =", spf_sieve(30)[2:])

    section("figure")
    t = spf_trace(100, 90)
    print(f"n = 100, x = 90: factors {t['factors']}, {len(t['frames'])} frames")

    section("factoring")
    spf = spf_table(10 ** 6)
    for x in (90, 720720, 999983, 524288):
        print(f"factorize_spf({x}) = {factorize_spf(x, spf)}")
    print("distinct_primes_spf(720720) =", distinct_primes_spf(720720, spf),
          " count_divisors_spf(720720) =", count_divisors_spf(720720, spf))
    for k in (6, 7):
        n = 10 ** k
        table = spf if k == 6 else spf_table(n)
        most = max(range(2, n + 1), key=lambda x: omega_big(x, table))
        print(f"most divisions for x <= 10^{k}: {omega_big(most, table)}, at x = {most}")

    spf7 = spf_table(10 ** 7)
    print("largest prime below 10**7:", max(x for x in range(9999900, 10 ** 7) if spf7[x] == x))
    # factorize tries d = 2 and the odd d with d*d <= x, the same d as is_prime
    print("values of d factorize tries on 9999991:", count_trial_divisions(9999991))

    section("same table three ways")
    n = 10 ** 6
    a, b, (lp, _) = spf_sieve(n), spf_table(n), linear_sieve(n)
    print("spf_sieve == spf_table == linear_sieve's lp, from 2 to 10**6:",
          a[2:] == list(b[2:]) == lp[2:])

    section("memory")
    n = 10 ** 7
    print(f"sys.getsizeof(spf_sieve(10**7)) = {sys.getsizeof(spf_sieve(n))}")
    print(f"sys.getsizeof(spf_table(10**7)) = {sys.getsizeof(spf_table(n))}")

    if "--time" in argv:
        section(f"timings, one run ({platform.machine()}, Python {sys.version.split()[0]})")
        for name, f, n in (("spf_sieve", spf_sieve, 10 ** 6),
                           ("spf_table", spf_table, 10 ** 6),
                           ("linear_sieve", linear_sieve, 10 ** 6),
                           ("spf_sieve", spf_sieve, 10 ** 7),
                           ("spf_table", spf_table, 10 ** 7),
                           ("linear_sieve", linear_sieve, 10 ** 7)):
            _, s = once(f, n)
            print(f"{name}(10**{len(str(n)) - 1}): {s:.3f} s")
        spf = spf_table(10 ** 6)
        _, s = once(factor_all, 10 ** 6, spf)
        print(f"factorize_spf on every x <= 10**6: {s:.2f} s")
        _, s = once(factor_all_trial, 10 ** 6)
        print(f"factorize (lesson 4) on every x <= 10**6: {s:.2f} s")
        rng = random.Random(20261204)
        for label, xs in (("10**5 random x <= 10**7", [rng.randint(2, 10 ** 7) for _ in range(10 ** 5)]),
                          ("10**5 times x = 9999991", [9999991] * 10 ** 5)):
            t0 = time.perf_counter()
            spf = spf_table(10 ** 7)
            a = [factorize_spf(x, spf) for x in xs]
            s1 = time.perf_counter() - t0
            b, s2 = once(lambda: [factorize(x) for x in xs])
            assert a == b
            print(f"{label}: spf_table(10**7) and factorize_spf {s1:.2f} s, factorize {s2:.2f} s")

    section("exercises")
    spf = spf_sieve(100)
    w = {x: omega_big(x, spf) for x in range(2, 101)}
    top = max(w.values())
    print("1.", top, [x for x in w if w[x] == top])
    # increasing order of p instead of decreasing: the last writer wins
    wrong = list(range(101))
    for p in (2, 3, 5, 7):
        for m in range(p * p, 101, p):
            wrong[m] = p
    bad = [m for m in range(2, 101) if wrong[m] != spf[m]]
    print("2.", wrong[30], len(bad), bad)
    spf6 = spf_table(10 ** 6)
    print("4.", factorize_spf(720720, spf6), count_divisors_spf(720720, spf6))
    print("5.", [x for x in range(2, 10 ** 6 + 1) if omega_big(x, spf6) == 19])


if __name__ == "__main__":
    main(sys.argv[1:])
