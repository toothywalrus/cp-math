"""Print every number and output that lesson 4 shows.

    python3 -m cpmath.lesson04            # a few seconds
    python3 -m cpmath.lesson04 --time     # also the timings (about 5 s more)
"""
import math
import platform
import sys
import time

from cpmath.trial_division import (count_trial_divisions, divisors, factorize,
                                   factorize_with_primes, is_prime,
                                   is_prime_wheel, primes_by_trial)

# The largest primes below 10^k, from the C++ demo's search; is_prime
# confirms each one below.
LARGEST_BELOW = {9: 999999937, 10: 9999999967, 12: 999999999989,
                 14: 99999999999973, 16: 9999999999999937}


def section(title):
    print(f"\n== {title}")


def trials_in_factorize(n):
    """How many d the factorize loop tries on n."""
    d, count = 2, 0
    while d * d <= n:
        count += 1
        while n % d == 0:
            n //= d
        d += 1 if d == 2 else 2
    return count, d, n


def best_time(f, *args, repeat=3):
    best = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        f(*args)
        t = time.perf_counter() - t0
        best = t if best is None else min(best, t)
    return best


def main(argv):
    print(sys.version.split()[0])

    section("opening numbers")
    n = 2 ** 31 - 1
    print(f"{n}: divisions by every d from 2 to isqrt: {math.isqrt(n) - 1}; "
          f"by 2 and odd d: {count_trial_divisions(n)}")
    p = 10 ** 18 - 11
    print(f"10**18 - 11 (prime, from the C++ demo): is_prime would do "
          f"{1 + len(range(3, math.isqrt(p) + 1, 2))} divisions")

    section("divisor pairs")
    n = 36
    print("divisors(36) =", divisors(36), " pairs:",
          [(d, n // d) for d in divisors(n) if d * d <= n])

    section("primality")
    for n in (97, 91, 2 ** 31 - 1, 10 ** 9 + 7):
        print(f"is_prime({n}) = {is_prime(n)}")
    print("primes below 100, mod 6:", sorted({p % 6 for p in range(5, 100) if is_prime(p)}))

    section("factorization")
    print("factorize(8730) =", factorize(8730))
    print("factorize(360) =", factorize(360))
    n = 10 ** 18 - 1
    print("factorize(10**18 - 1) =", factorize(n))
    count, d, left = trials_in_factorize(n)
    print(f"  the loop tried {count} values of d and stopped at d = {d} with n = {left}")

    section("how many divisions")
    for k, p in LARGEST_BELOW.items():
        if k <= 14:
            assert is_prime(p)
        print(f"10^{k}: largest prime below is {p}; is_prime does {count_trial_divisions(p)} divisions")

    section("how many prime factors at most")
    prod, k, p = 1, 0, 1
    while True:
        p += 1
        if not is_prime(p):
            continue
        if prod * p > 10 ** 18:
            break
        prod *= p
        k += 1
    print(f"product of the first {k} primes = {prod} <= 10**18 < product of the first {k + 1}")
    print("largest e with 2**e <= 10**18:", (10 ** 18).bit_length() - 1)

    section("dividing by primes only")
    primes = primes_by_trial(1000)
    print("primes up to 1000:", len(primes), " up to 10**6:", len(primes_by_trial(10 ** 6)))
    big = primes_by_trial(10 ** 6)
    p = 99999999977
    r = math.isqrt(p)
    print(f"p = {p}: isqrt = {r}; is_prime divides {count_trial_divisions(p)} times, "
          f"primes only: {sum(1 for q in big if q <= r)} times")
    print("factorize_with_primes(10**12 - 1, primes up to 10**6) =",
          factorize_with_primes(10 ** 12 - 1, big))

    if "--time" in argv:
        section(f"timings, best of 3 ({platform.machine()}, Python {sys.version.split()[0]})")
        for k, p in LARGEST_BELOW.items():
            a = best_time(is_prime, p)
            b = best_time(is_prime_wheel, p)
            print(f"10^{k}: is_prime {a:.4f} s, is_prime_wheel {b:.4f} s  "
                  f"(is_prime({p}) = {is_prime(p)})")
        print(f"primes_by_trial(10**6): {best_time(primes_by_trial, 10 ** 6):.2f} s")

    section("exercises")
    count, d, left = trials_in_factorize(9991)
    print("1.", factorize(9991), "d tried until the factor 97:", 1 + len(range(3, 98, 2)))
    print("2.", is_prime(1000003), count_trial_divisions(1000003))
    best = max(range(2, 10 ** 6 + 1), key=lambda n: (len(factorize(n)), -n)) if "--slow" in argv else 510510
    print("3.", best, factorize(510510), len(factorize(510510)))
    print("5.", len(divisors(360)), divisors(360))
    lo = 46340 ** 2
    primes = primes_by_trial(46349)      # 46349 is the first prime above isqrt(2**31 - 1)
    bad = [n for n in range(lo, 2 ** 31) if factorize_with_primes(n, primes) == [(n, 1)]]
    print("6.", lo, 46341 ** 2, len(bad), bad[0], bad[-1])


if __name__ == "__main__":
    main(sys.argv[1:])
