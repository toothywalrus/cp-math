"""Print every number and output that lesson 12 shows.

    python3 -m cpmath.lesson12            # a second or two
    python3 -m cpmath.lesson12 --time     # also the timings (about 10 s more)
"""
import platform
import sys
import time

from cpmath.power import (fib_doubling, fib_matrix, linear_recurrence, mat_pow, mul_mod,
                          pow_mod, pow_mod_digits, pow_mod_left)
from cpmath.power_trace import power_trace

MOD = 10 ** 9 + 7


def section(title):
    print(f"\n== {title}")


def best_of(k, f, *args):
    """The fastest of k runs, in seconds."""
    best = None
    for _ in range(k):
        t0 = time.perf_counter()
        f(*args)
        s = time.perf_counter() - t0
        best = s if best is None else min(best, s)
    return best


def naive_pow(a, n, m):
    r = 1 % m
    for _ in range(n):
        r = r * a % m
    return r


def counted_pow(a, n, m):
    """pow_mod's loop, counting its squarings and its multiplications into result."""
    result, base, sq, mul = 1 % m, a % m, 0, 0
    while n:
        if n & 1:
            result = result * base % m
            mul += 1
        base = base * base % m
        sq += 1
        n >>= 1
    return result, sq, mul


def fib_list(n, m):
    f = [0, 1]
    for _ in range(n - 1):
        f.append((f[-1] + f[-2]) % m)
    return f[:n + 1]


def main(argv):
    print(sys.version.split()[0])

    section("opening")
    n = 10 ** 18
    r, sq, mul = counted_pow(3, n, MOD)
    print(f"pow_mod(3, 10**18, MOD) = {r}, pow(3, 10**18, MOD) = {pow(3, n, MOD)}")
    print(f"10**18 has {n.bit_length()} bits, {bin(n).count('1')} of them 1: "
          f"{sq} squarings, {mul} multiplications into result")

    section("figure")
    t = power_trace(7, 45, 1000)
    print(f"7^45 mod 1000 = {t['result']} ({len(t['frames'])} frames), pow: {pow(7, 45, 1000)}, "
          f"45 = {bin(45)[2:]}")

    section("checks")
    for a, n, m in ((2, 10, 1000), (-3, 7, 11), (5, 0, 7), (5, 0, 1), (0, 0, 7), (10 ** 30, 10 ** 20, 97)):
        print(f"pow_mod({a}, {n}, {m}) = {pow_mod(a, n, m)}, pow_mod_left = {pow_mod_left(a, n, m)}, "
              f"pow = {pow(a, n, m)}")

    section("pow")
    print(f"pow(3, 4, -7) = {pow(3, 4, -7)}  pow(3, 4) % -7 = {3 ** 4 % -7}")
    for expr in ("pow(3, 4, 0)", "pow(3, -1, 7)", "pow(3, -2, 7)", "pow(2, -1, 4)", "pow(3, -1)"):
        try:
            print(f"{expr} = {eval(expr)}")
        except Exception as err:
            print(f"{expr} -> {type(err).__name__}: {err}")
    print(f"sys.int_info.bits_per_digit = {sys.int_info.bits_per_digit}")

    section("matrices")
    print("[[1, 1], [1, 0]]**10 mod 1000 =", mat_pow([[1, 1], [1, 0]], 10, 1000))
    print("F(0..12) =", fib_list(12, 10 ** 9))
    print(f"fib_matrix(10**18, MOD) = {fib_matrix(10 ** 18, MOD)}, "
          f"fib_doubling(10**18, MOD) = {fib_doubling(10 ** 18, MOD)}")
    print(f"F(92) exactly = {fib_doubling(92, 10 ** 30)[0]}, F(93) = {fib_doubling(93, 10 ** 30)[0]}, "
          f"2**63 - 1 = {2 ** 63 - 1}")
    trib = [0, 1, 1]
    for _ in range(30):
        trib.append(trib[-1] + trib[-2] + trib[-3])
    print(f"tribonacci by the loop, x(30) = {trib[30]}; linear_recurrence([1, 1, 1], [0, 1, 1], 30, 10**12) = "
          f"{linear_recurrence([1, 1, 1], [0, 1, 1], 30, 10 ** 12)}")
    print(f"linear_recurrence([1, 1, 1], [0, 1, 1], 10**18, MOD) = "
          f"{linear_recurrence([1, 1, 1], [0, 1, 1], 10 ** 18, MOD)}")

    section("huge exponents")
    digits = "".join(str(i % 10) for i in range(1, 5001))
    print(f"exponent with {len(digits)} digits: pow_mod_digits(2, s, MOD) = {pow_mod_digits(2, digits, MOD)}")
    old = sys.get_int_max_str_digits()
    sys.set_int_max_str_digits(0)
    big = int(digits)
    sys.set_int_max_str_digits(old)
    print(f"pow(2, int(s), MOD) = {pow(2, big, MOD)}")
    print(f"with the exponent reduced mod MOD: pow(2, int(s) % MOD, MOD) = {pow(2, big % MOD, MOD)}")

    section("64-bit")
    m = 10 ** 18 + 9
    print(f"m = {m}: pow(3, 10**18, m) = {pow(3, 10 ** 18, m)}; mul_mod({m - 1}, {m - 2}, m) = "
          f"{mul_mod(m - 1, m - 2, m)} (exact {(m - 1) * (m - 2) % m})")
    print(f"(m - 1)**2 = {(m - 1) ** 2} > 2**63 - 1: {(m - 1) ** 2 > 2 ** 63 - 1}; "
          f"< 2**127: {(m - 1) ** 2 < 2 ** 127}")
    print(f"the C++ demo's checksums: sum of pow(3 + i, 10**18, MOD) for i < 10**6, mod MOD = "
          f"{sum(pow(3 + i, 10 ** 18, MOD) for i in range(10 ** 6)) % MOD}; "
          f"sum of pow(3 + i, 10**18, m) for i < 10**5, mod m = "
          f"{sum(pow(3 + i, 10 ** 18, m) for i in range(10 ** 5)) % m}")

    old = sys.get_int_max_str_digits()
    if "--time" in argv:
        section(f"timings, best of 5 ({platform.machine()}, Python {sys.version.split()[0]})")
        s = best_of(5, naive_pow, 3, 10 ** 6, MOD)
        print(f"naive loop, 10**6 multiplications: {s:.3f} s, so 10**18 would take "
              f"{s * 10 ** 12 / 3.156e7:.0f} years")
        print(f"pow_mod(3, 10**18, MOD): {best_of(5, pow_mod, 3, 10 ** 18, MOD) * 1e6:.1f} us")
        print(f"pow_mod_left(3, 10**18, MOD): {best_of(5, pow_mod_left, 3, 10 ** 18, MOD) * 1e6:.1f} us")
        print(f"pow(3, 10**18, MOD): {best_of(5, pow, 3, 10 ** 18, MOD) * 1e6:.2f} us")
        for e in (10 ** 5, 10 ** 6):
            s1 = best_of(5, lambda: pow(3, e) % MOD)
            s2 = best_of(5, pow, 3, e, MOD)
            sys.set_int_max_str_digits(0)
            ndig = len(str(3 ** e))
            sys.set_int_max_str_digits(old)
            print(f"pow(3, {e}) % MOD: {s1 * 1e3:.2f} ms; pow(3, {e}, MOD): {s2 * 1e6:.2f} us; "
                  f"3**{e} has {ndig} digits")
        print(f"fib_matrix(10**18, MOD): {best_of(5, fib_matrix, 10 ** 18, MOD) * 1e6:.0f} us; "
              f"fib_doubling: {best_of(5, fib_doubling, 10 ** 18, MOD) * 1e6:.0f} us")

    section("exercises")
    print("1.", bin(1000)[2:], 1000 .bit_length(), bin(1000).count("1"), counted_pow(5, 1000, 7)[1:])
    print("2.", "n = 2**10 - 1:", counted_pow(3, 2 ** 10 - 1, 7)[1:], " n = 2**9:", counted_pow(3, 2 ** 9, 7)[1:])
    print("3.", fib_matrix(10, 1000), mat_pow([[1, 1], [1, 0]], 10, 10 ** 6))
    period = next(k for k in range(1, 1000) if fib_doubling(k, 10) == (0, 1))
    print("4.", [fib_doubling(n, 10)[0] for n in range(0, 20)], fib_doubling(60, 10), "period", period)
    print("5.", pow_mod_digits(3, "1" + "0" * 21, 1000), pow(3, 10 ** 21, 1000), pow(3, 100, 1000))


if __name__ == "__main__":
    main(sys.argv[1:])
