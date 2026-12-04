"""Print every number and output that lesson 5 shows.

    python3 -m cpmath.lesson05            # a few seconds
    python3 -m cpmath.lesson05 --time     # also the timings (about 15 s more)
"""
import math
import platform
import sys
import time

from cpmath.sieve import count_primes, crossings, primes_up_to, sieve, sieve_flags
from cpmath.sieve_trace import sieve_trace
from cpmath.trial_division import is_prime, primes_by_trial

MERTENS = 0.2614972128476428   # the Meissel-Mertens constant M


def section(title):
    print(f"\n== {title}")


def once(f, *args):
    t0 = time.perf_counter()
    r = f(*args)
    return r, time.perf_counter() - t0


def crossed_by(n):
    """m -> the primes p that sieve(n) crosses m out with."""
    by = {}
    for p in primes_up_to(math.isqrt(n)):
        for m in range(p * p, n + 1, p):
            by.setdefault(m, []).append(p)
    return by


def main(argv):
    print(sys.version.split()[0])

    section("opening")
    print("pi(10**7) =", count_primes(10 ** 7))
    print("primes up to 100:", primes_up_to(100))

    section("figure")
    t = sieve_trace(60)
    print(f"n = 60: {len(t['primes'])} primes, {t['composites']} composites, {t['writes']} writes")

    section("writes")
    print(f"{'n':>6} {'writes':>12} {'n*sum 1/p, p<=sqrt n':>21} {'n ln ln n':>12} "
          f"{'composites':>11} {'from 2p':>12}")
    for k in range(2, 9):
        n = 10 ** k
        bound = n * sum(1 / p for p in primes_up_to(math.isqrt(n)))
        print(f"{'10^' + str(k):>6} {crossings(n):>12} {round(bound):>21} "
              f"{round(n * math.log(math.log(n))):>12} {n - 1 - count_primes(n):>11} "
              f"{crossings(n, 'double'):>12}")

    section("Mertens")
    ps = primes_up_to(10 ** 8)
    s, i = 0.0, 0
    for k in range(1, 9):
        x = 10 ** k
        while i < len(ps) and ps[i] <= x:
            s += 1 / ps[i]
            i += 1
        print(f"x = 10^{k}: sum of 1/p = {s:.4f}, minus ln ln x = {s - math.log(math.log(x)):.4f}")
    print(f"M = {MERTENS:.4f}; M - ln 2 = {MERTENS - math.log(2):.4f}")

    section("memory")
    n = 10 ** 7
    print(f"sys.getsizeof(sieve(10**7)) = {sys.getsizeof(sieve(n))}")
    print(f"sys.getsizeof(sieve_flags(10**7)) = {sys.getsizeof(sieve_flags(n))}")
    print(f"sys.getsizeof([True] * (10**7 + 1)) = {sys.getsizeof([True] * (n + 1))}")

    if "--time" in argv:
        section(f"timings, one run ({platform.machine()}, Python {sys.version.split()[0]})")
        for name, f, n in (("primes_by_trial", primes_by_trial, 10 ** 6),
                           ("sieve", sieve, 10 ** 6),
                           ("sieve_flags", sieve_flags, 10 ** 6),
                           ("sieve", sieve, 10 ** 7),
                           ("sieve_flags", sieve_flags, 10 ** 7),
                           ("primes_up_to", primes_up_to, 10 ** 7),
                           ("count_primes", count_primes, 10 ** 8),
                           ("primes_up_to", primes_up_to, 10 ** 8)):
            _, s = once(f, n)
            print(f"{name}(10**{round(math.log10(n))}): {s:.3f} s")

    section("exercises")
    by = crossed_by(100)
    print("1.", [m for m, ps in by.items() if len(ps) == 3], max(len(v) for v in by.values()),
          "42 crossed by", by[42])
    by120 = crossed_by(120)
    print("2.", sorted(m for m, ps in by120.items() if ps[0] == 7))
    print("3.", crossings(200), crossings(200, "double"))
    n = 10 ** 8
    print("5.", crossings(n), n - 1 - count_primes(n), crossings(n) - (n - 1 - count_primes(n)))
    assert all(is_prime(p) for p in primes_up_to(1000))


if __name__ == "__main__":
    main(sys.argv[1:])
