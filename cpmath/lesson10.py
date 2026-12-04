"""Print every number and output that lesson 10 shows.

    python3 -m cpmath.lesson10            # a few seconds
    python3 -m cpmath.lesson10 --time     # also the timings (about 10 s more)
"""
import math
import platform
import sys
import time

from cpmath.divisors import num_divisors
from cpmath.factorial_primes import (binomial_exponent, carries, digit_sum,
                                     factorial_divisible, factorial_factorization, legendre,
                                     legendre_digits, smallest_factorial_multiple,
                                     trailing_zeros)
from cpmath.legendre_trace import legendre_trace


def section(title):
    print(f"\n== {title}")


def once(f, *args):
    t0 = time.perf_counter()
    r = f(*args)
    return r, time.perf_counter() - t0


def zeros_by_division(x, base=10):
    """Trailing zeros of the integer x > 0 in base, by dividing."""
    k = 0
    while x % base == 0:
        x //= base
        k += 1
    return k


def to_base(n, b):
    digits = []
    while n:
        n, r = divmod(n, b)
        digits.append(str(r))
    return "".join(reversed(digits)) or "0"


def main(argv):
    print(sys.version.split()[0])

    section("opening")
    n = 10 ** 18
    print(f"legendre(10**18, 5) = {legendre(n, 5)}, legendre(10**18, 2) = {legendre(n, 2)}")
    print("trailing_zeros(10**18) =", trailing_zeros(n))
    print("terms for 100000!, p = 5:", [10 ** 5 // 5 ** k for k in range(1, 8)],
          "sum", legendre(10 ** 5, 5))
    old_limit = sys.get_int_max_str_digits()
    sys.set_int_max_str_digits(0)
    print("digits of 100000!:", len(str(math.factorial(10 ** 5))))
    sys.set_int_max_str_digits(old_limit)

    section("figure")
    t = legendre_trace(50, [2, 5])
    print(f"n = 50: totals {t['totals']}, {len(t['frames'])} frames")
    print("terms for p = 2:", [50 // 2 ** k for k in range(1, 6)],
          " for p = 5:", [50 // 5 ** k for k in range(1, 3)])

    section("digit form")
    for n, p in ((100, 2), (100, 3), (100, 5), (10 ** 18, 5)):
        print(f"n = {n}, p = {p}: base {p} {to_base(n, p) if n < 10 ** 6 else '...'}, "
              f"s_p = {digit_sum(n, p)}, (n - s_p) / (p - 1) = {legendre_digits(n, p)}, "
              f"legendre = {legendre(n, p)}")

    section("n! factored")
    f = factorial_factorization(20)
    print("factorial_factorization(20) =", f)
    print("product == 20!:", math.prod(p ** e for p, e in f) == math.factorial(20),
          " d(20!) =", num_divisors(f))

    section("trailing zeros")
    x = math.factorial(1000)
    for base in (10, 2, 12, 16, 30):
        print(f"1000! in base {base}: trailing_zeros {trailing_zeros(1000, base)}, "
              f"by dividing {zeros_by_division(x, base)}")
    zs = [trailing_zeros(n) for n in range(0, 131)]
    print("Z(n) for n = 0..30:", zs[:31])
    print("jumps by 2 or more up to 130:", [(n, zs[n - 1], zs[n]) for n in range(1, 131)
                                            if zs[n] - zs[n - 1] >= 2])
    print("k < 30 that no Z(n) equals:", [k for k in range(30) if k not in zs])
    try:
        str(math.factorial(10 ** 4))
    except ValueError as err:
        print("str(math.factorial(10**4)):", err)

    section("divisibility")
    for m in (10 ** 6, 2 ** 10 * 3 ** 5, 7 ** 10, 1000003, 2 ** 20):
        s = smallest_factorial_multiple(m)
        print(f"smallest n with {m} | n!: {s} (divides {s}!: {factorial_divisible(s, m)}, "
              f"{s - 1}!: {factorial_divisible(s - 1, m)})")

    section("binomials")
    for p in (2, 3, 5, 7):
        print(f"C(100, 50), p = {p}: Legendre {binomial_exponent(100, 50, p)}, "
              f"carries {carries(50, 50, p)}, by division "
              f"{zeros_by_division(math.comb(100, 50), p)}")

    if "--time" in argv:
        section(f"timings, one run ({platform.machine()}, Python {sys.version.split()[0]})")
        _, s = once(trailing_zeros, 10 ** 18)
        print(f"trailing_zeros(10**18): {s * 1e6:.0f} us")
        x, s1 = once(math.factorial, 10 ** 5)
        _, s2 = once(zeros_by_division, x)
        print(f"math.factorial(10**5): {s1:.2f} s, its zeros by dividing: {s2:.2f} s; "
              f"trailing_zeros(10**5): {trailing_zeros(10 ** 5)}")
        for k in (6, 7):
            f, s = once(factorial_factorization, 10 ** k)
            print(f"factorial_factorization(10**{k}): {s:.2f} s, {len(f)} primes")

    section("exercises")
    print("1.", trailing_zeros(1000), trailing_zeros(1000, 12), legendre(1000, 2), legendre(1000, 3))
    print("2.", [k for k in range(30) if k not in zs])
    print("3.", smallest_factorial_multiple(7 ** 10), legendre(62, 7), legendre(63, 7))
    print("4.", [n for n in range(1, 2000) if legendre(n, 2) == n - 1][:12])
    print("5.", binomial_exponent(100, 50, 2), to_base(50, 2), carries(50, 50, 2))


if __name__ == "__main__":
    main(sys.argv[1:])
