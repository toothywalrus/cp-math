"""Print every number and output that lesson 6 shows.

    python3 -m cpmath.lesson06            # a few seconds
    python3 -m cpmath.lesson06 --time     # also the timings (about 20 s more)
"""
import platform
import sys
import time

from cpmath.linear_sieve import (divisor_counts, divisor_sums, linear_sieve,
                                 linear_sieve_counts, mobius_sieve, multiplicative,
                                 omega_sieve, phi_sieve)
from cpmath.linear_sieve_trace import linear_sieve_trace
from cpmath.sieve import count_primes, crossings, sieve, sieve_flags


def section(title):
    print(f"\n== {title}")


def once(f, *args):
    t0 = time.perf_counter()
    r = f(*args)
    return r, time.perf_counter() - t0


def main(argv):
    print(sys.version.split()[0])

    section("writes")
    for k in (6, 7):
        n = 10 ** k
        writes, tests, largest = linear_sieve_counts(n)
        print(f"n = 10^{k}: composites {n - 1 - count_primes(n)}, linear sieve writes {writes}, "
              f"primes looked at {tests}, Eratosthenes writes {crossings(n)}")
        print(f"  largest i * p computed: {largest} (2n = {2 * n})")

    section("figure")
    t = linear_sieve_trace(50)
    print(f"n = 50: {len(t['primes'])} primes, {t['writes']} writes, {len(t['frames'])} frames")
    lp, primes = linear_sieve(30)
    print("lp[2..30] =", lp[2:])

    section("multiplicative functions")
    n = 36
    print("d(1..12) =", divisor_counts(12)[1:])
    print("d(36) =", divisor_counts(n)[n], " sigma(36) =", divisor_sums(n)[n])
    print("mu(1..12) =", mobius_sieve(12)[1:])
    print("phi(1..12) =", phi_sieve(12)[1:])
    print("omega(1..12) =", omega_sieve(12)[1:])

    section("memory")
    lp, primes = linear_sieve(10 ** 7)
    print(f"sys.getsizeof(lp) for 10**7 = {sys.getsizeof(lp)}, "
          f"len(primes) = {len(primes)}, sys.getsizeof(primes) = {sys.getsizeof(primes)}")

    if "--time" in argv:
        section(f"timings, one run ({platform.machine()}, Python {sys.version.split()[0]})")
        for name, f, n in (("sieve", sieve, 10 ** 6),
                           ("sieve_flags", sieve_flags, 10 ** 6),
                           ("linear_sieve", linear_sieve, 10 ** 6),
                           ("phi_sieve", phi_sieve, 10 ** 6),
                           ("divisor_counts", divisor_counts, 10 ** 6),
                           ("sieve", sieve, 10 ** 7),
                           ("sieve_flags", sieve_flags, 10 ** 7),
                           ("linear_sieve", linear_sieve, 10 ** 7)):
            _, s = once(f, n)
            print(f"{name}(10**{len(str(n)) - 1}): {s:.3f} s")

    section("exercises")
    t = linear_sieve_trace(50)
    labels = t["frames"][-1]["labels"]
    print("1.", labels["36"], labels["45"])
    per_i = {}
    for m, lab in labels.items():
        i = int(lab.split("·")[0])
        per_i.setdefault(i, []).append(int(m))
    best = max(per_i, key=lambda i: len(per_i[i]))
    print("   most writes:", best, sorted(per_i[best]))
    print("2.", linear_sieve_counts(100))
    phi, mu, d = phi_sieve(200), mobius_sieve(200), divisor_counts(200)
    print("3.", phi[45], mu[45], d[45], "->", phi[90], mu[90], d[90], "|", phi[135], mu[135], d[135])
    sigma = divisor_sums(10 ** 4)
    print("5.", [m for m in range(1, 10 ** 4 + 1) if sigma[m] == 2 * m])
    f = multiplicative(12, lambda p, e: 1)
    print("   f(p**e) = 1 gives", f[1:])


if __name__ == "__main__":
    main(sys.argv[1:])
