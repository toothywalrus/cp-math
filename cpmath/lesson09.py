"""Print every number and output that lesson 9 shows.

    python3 -m cpmath.lesson09            # about ten seconds
    python3 -m cpmath.lesson09 --time     # also the timings (about 20 s more)
"""
import math
import platform
import sys
import time
import tracemalloc

from cpmath.divisor_sieve_trace import divisor_sieve_trace
from cpmath.divisors import (divisor_count_sieve, divisor_lists, divisor_sum_sieve,
                             divisors_from_factors, harmonic_steps, max_divisors,
                             num_divisors, sum_divisors)
from cpmath.linear_sieve import divisor_counts
from cpmath.trial_division import divisors, factorize, is_prime

EULER_GAMMA = 0.5772156649015329


def section(title):
    print(f"\n== {title}")


def once(f, *args):
    t0 = time.perf_counter()
    r = f(*args)
    return r, time.perf_counter() - t0


def main(argv):
    print(sys.version.split()[0])

    section("opening")
    x = 735134400
    f = factorize(x)
    print(f"factorize({x}) = {f}")
    print(f"num_divisors = {num_divisors(f)}, sum_divisors = {sum_divisors(f)}")
    print(f"isqrt({x}) = {math.isqrt(x)}: the values of d lesson 4's divisors() tries")

    section("formulas")
    f = factorize(360)
    print(f"factorize(360) = {f}: d = {num_divisors(f)}, sigma = {sum_divisors(f)}")
    print(f"divisors_from_factors = {divisors_from_factors(f)}")
    print("same as lesson 4's divisors(360):", divisors_from_factors(f) == divisors(360))

    section("most divisors")
    print(f"{'limit':>6} {'most d(n)':>9} {'smallest n with it':>20} {'limit**(1/3)':>12}")
    for k in range(1, 19):
        most, n = max_divisors(10 ** k)
        print(f"{'10^' + str(k):>6} {most:>9} {n:>20} {round(10 ** (k / 3)):>12}")
    print("2 * sqrt(10**18) =", 2 * 10 ** 9)

    section("figure")
    t = divisor_sieve_trace(30)
    print(f"n = 30: {t['steps']} steps, {len(t['frames'])} frames")
    print("d(1..30) =", divisor_count_sieve(30)[1:])

    section("harmonic steps")
    print(f"{'n':>6} {'steps':>12} {'n ln n + (2g-1) n':>18} {'difference':>10} {'sqrt n':>7}")
    for k in range(3, 8):
        n = 10 ** k
        est = n * math.log(n) + (2 * EULER_GAMMA - 1) * n
        s = harmonic_steps(n)
        print(f"{'10^' + str(k):>6} {s:>12} {est:>18.0f} {s - est:>10.0f} {math.isqrt(n):>7}")

    section("perfect numbers")
    for p in range(2, 32):
        if is_prime(p) and is_prime(2 ** p - 1):
            n = 2 ** (p - 1) * (2 ** p - 1)
            if n > 10 ** 18:
                print(f"p = {p}: {n} > 10**18")
                break
            print(f"p = {p}: 2**p - 1 = {2 ** p - 1} is prime, n = {n}, "
                  f"sigma(n) = 2n: {sum_divisors(factorize(n)) == 2 * n}")
    s = divisor_sum_sieve(10 ** 6)
    print("perfect n <= 10**6 by the sieve:", [n for n in range(1, 10 ** 6 + 1) if s[n] == 2 * n])

    if "--time" in argv:
        section(f"timings, one run ({platform.machine()}, Python {sys.version.split()[0]})")
        _, t1 = once(divisors, x)
        _, t2 = once(lambda: divisors_from_factors(factorize(x)))
        print(f"divisors({x}) (lesson 4): {t1 * 1000:.1f} ms; "
              f"divisors_from_factors(factorize(...)): {t2 * 1000:.1f} ms")
        for name, fn in (("divisor_count_sieve", divisor_count_sieve),
                         ("divisor_sum_sieve", divisor_sum_sieve),
                         ("divisor_counts (lesson 6)", divisor_counts),
                         ("divisor_lists", divisor_lists)):
            _, s = once(fn, 10 ** 6)
            print(f"{name}(10**6): {s:.2f} s")
        tracemalloc.start()
        lists = divisor_lists(10 ** 6)
        size, _ = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        print(f"divisor_lists(10**6): {sum(map(len, lists))} divisors, {size} bytes traced")

    section("exercises")
    d = divisor_count_sieve(30)
    print("1.", [m for m in range(1, 31) if d[m] % 2 == 1])
    d = divisor_count_sieve(10 ** 4)
    print("2.", min(n for n in range(1, 10 ** 4) if d[n] == 12),
          min(n for n in range(1, 10 ** 4) if d[n] == 16))
    s = divisor_sum_sieve(10 ** 6)
    odd = [n for n in range(1, 10 ** 6 + 1) if s[n] % 2 == 1]
    print("3.", len(odd), odd[:10])
    print("4.", max_divisors(10 ** 4), [n for n in range(1, 10 ** 4 + 1) if d[n] == 64])
    n = 2 ** 12 * (2 ** 13 - 1)
    print("5.", n, factorize(n), sum_divisors(factorize(n)), 2 * n)


if __name__ == "__main__":
    main(sys.argv[1:])
