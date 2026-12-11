"""Print every number and output that lesson 17 shows.

    python3 -m cpmath.lesson17            # a few seconds
    python3 -m cpmath.lesson17 --time     # also the timings (about a minute)
"""
import platform
import sys
import time
from math import gcd

from cpmath.bsgs_trace import bsgs_trace
from cpmath.discrete_log import (discrete_log, discrete_log_coprime, has_primitive_root,
                                 is_primitive_root, order, order_naive, primitive_root)
from cpmath.sieve import primes_up_to
from cpmath.totient import phi
from cpmath.trial_division import factorize, is_prime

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
    for a in (3, 2):
        print(f"{a}^k mod 7 for k = 1..6: {[pow(a, k, 7) for k in range(1, 7)]}")
    x = discrete_log(5, 123456789, MOD)
    print(f"discrete_log(5, 123456789, 10**9 + 7) = {x}; pow(5, {x}, 10**9 + 7) = {pow(5, x, MOD)}")

    section("order")
    print(f"order(a, 13) for a = 1..12: {[order(a, 13) for a in range(1, 13)]}")
    print(f"order(a, 12) for a = 0..11: {[order(a, 12) for a in range(12)]}")
    print(f"phi(10**9 + 7) = {phi(MOD)} = {' * '.join(f'{p}' + (f'^{e}' if e > 1 else '') for p, e in factorize(phi(MOD)))}; "
          f"order(2, 10**9 + 7) = {order(2, MOD)}")
    print(f"1/7 = 0.{str(10 ** 18 // 7).rjust(18, '0')}...; order(10, 7) = {order(10, 7)}; "
          f"order(10, 13) = {order(10, 13)}; order(10, 17) = {order(10, 17)}")

    section("primitive roots")
    print(f"is_primitive_root(g, 7) for g = 1..6: {[is_primitive_root(g, 7) for g in range(1, 7)]}")
    print(f"primitive roots mod 13: {[g for g in range(1, 13) if is_primitive_root(g, 13)]}, "
          f"phi(12) = {phi(12)}")
    print(f"m <= 30 with a primitive root: {[m for m in range(1, 31) if has_primitive_root(m)]}")
    for m in (7, 23, MOD, 998244353, 8, 12, 15):
        print(f"primitive_root({m}) = {primitive_root(m)}")
    worst, where = max((primitive_root(p), p) for p in primes_up_to(10 ** 6) if p > 2)
    print(f"largest smallest primitive root over the odd primes below 10**6: {worst}, for p = {where}")

    section("bsgs")
    t = bsgs_trace(5, 6, 23)
    print(f"figure: bsgs_trace(5, 6, 23): {len(t['frames'])} frames, x = {t['result']}")
    print(f"powers of 5 mod 23, x = 0..21: {[pow(5, k, 23) for k in range(22)]}")
    print(f"discrete_log_coprime(5, 6, 23) = {discrete_log_coprime(5, 6, 23)}")
    print(f"discrete_log_coprime(2, 3, 7) = {discrete_log_coprime(2, 3, 7)}; powers of 2 mod 7: "
          f"{sorted({pow(2, k, 7) for k in range(6)})}")
    print(f"discrete_log_coprime(4, 1, 15) = {discrete_log_coprime(4, 1, 15)}, "
          f"discrete_log_coprime(4, 4, 15) = {discrete_log_coprime(4, 4, 15)}")

    section("gcd > 1")
    print(f"2^x mod 24 for x = 0..9: {[pow(2, k, 24) for k in range(10)]}")
    for b in (16, 8, 1, 2, 3, 0):
        print(f"discrete_log(2, {b}, 24) = {discrete_log(2, b, 24)}")
    # the reduction for 2^x == 16 (mod 24), step by step
    a, b, m, k, c = 2, 16, 24, 0, 1
    steps = [f"{c}·2^(x-{k}) ≡ {b} (mod {m})"]
    while True:
        g = gcd(a, m)
        if g == 1:
            break
        b, m, k = b // g, m // g, k + 1
        c = c * (a // g) % m
        steps.append(f"{c}·2^(x-{k}) ≡ {b} (mod {m})")
    print(" -> ".join(steps))
    print(f"discrete_log_coprime(2, {b}, {m}) = {discrete_log_coprime(2, b, m)}, so x = {k} + "
          f"{discrete_log_coprime(2, b, m)} = {k + discrete_log_coprime(2, b, m)}")
    print(f"n = 5 for m = 24, pow(2, 5, 24) = {pow(2, 5, 24)}; discrete_log_coprime(2, 16, 24) -> ", end="")
    try:
        discrete_log_coprime(2, 16, 24)
    except ValueError as e:
        print(f"ValueError: {e}")

    section("C++ check")
    print(f"discrete_log(5, 2, 10**9 + 7) = {discrete_log(5, 2, MOD)}")
    print(f"is_prime(10**9 + 7) = {is_prime(MOD)}")

    if "--time" in argv:
        section(f"timings ({platform.machine()}, Python {sys.version.split()[0]})")
        s, x = best_of_3(lambda: discrete_log(5, 123456789, MOD))
        print(f"discrete_log(5, 123456789, 10**9 + 7) = {x}: {s * 1000:.1f} ms (best of 3)")
        p = 10 ** 7 + 19
        g = primitive_root(p)
        b = pow(g, p - 2, p)
        s, x = best_of_3(lambda: discrete_log(g, b, p))
        print(f"p = {p} (prime: {is_prime(p)}), g = {g}, b = g^(p-2) mod p = {b}:")
        print(f"  discrete_log: x = {x}, {s * 1000:.2f} ms (best of 3)")
        t0 = time.perf_counter()
        v, y = 1, 0
        while v != b:
            v, y = v * g % p, y + 1
        print(f"  trying x = 0, 1, 2, ...: x = {y}, {time.perf_counter() - t0:.2f} s (one run)")
        s, k = best_of_3(lambda: order(2, MOD))
        print(f"order(2, 10**9 + 7) = {k}: {s * 1000:.3f} ms (best of 3)")
        t0 = time.perf_counter()
        k = order_naive(3, p)
        print(f"order_naive(3, {p}) = {k}: {time.perf_counter() - t0:.2f} s; order: {order(3, p)}")

    section("exercises")
    print("1.", order(2, 11), order(2, 17))
    print("2.", primitive_root(23), sum(1 for g in range(1, 23) if is_primitive_root(g, 23)),
          [order(g, 23) for g in (2, 3, 4)])
    print("3.", [pow(3, j, 17) for j in range(5)], pow(3, 5, 17), pow(pow(3, 5, 17), -1, 17),
          11 * pow(pow(3, 5, 17), -1, 17) % 17, discrete_log(3, 11, 17))
    print("5.", order(10, 41), f"1/41 = 0.{str(10 ** 20 // 41).rjust(20, '0')}...", (10 ** 5 - 1) // 41)


if __name__ == "__main__":
    main(sys.argv[1:])
