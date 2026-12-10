"""Print every number and output that lesson 11 shows.

    python3 -m cpmath.lesson11            # under a second
    python3 -m cpmath.lesson11 --time     # also the timings (a few seconds more)
"""
import math
import platform
import sys
import time

from cpmath.division import trunc_mod
from cpmath.factorial_primes import legendre
from cpmath.modular import (MOD, congruent, count_pairs_divisible, count_subarrays_divisible,
                            decimal_mod, factorial_mod, poly_mod, prod_mod)
from cpmath.residues_trace import residues_trace
from cpmath.trial_division import is_prime


def section(title):
    print(f"\n== {title}")


def once(f, *args):
    t0 = time.perf_counter()
    r = f(*args)
    return r, time.perf_counter() - t0


def exact_product(n):
    """1 * 2 * ... * n on Python's big integers, one multiplication per factor."""
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


def divisible_subarrays(nums, k):
    return [nums[l:r] for l in range(len(nums)) for r in range(l + 1, len(nums) + 1)
            if sum(nums[l:r]) % k == 0]


def brute_subarrays(nums, k):
    return sum(sum(nums[l:r]) % k == 0
               for l in range(len(nums)) for r in range(l + 1, len(nums) + 1))


def main(argv):
    print(sys.version.split()[0])

    section("opening")
    n = 10 ** 5
    print(f"factorial_mod(10**5, MOD) = {factorial_mod(n, MOD)}")
    print(f"math.factorial(10**5) % MOD = {math.factorial(n) % MOD}")

    section("congruences")
    for a, b, m in ((-7, 3, 5), (38, 8, 15), (-53, 8, 15), (10 ** 18 + 3, 3, 10 ** 9 + 7)):
        print(f"congruent({a}, {b}, {m}) = {congruent(a, b, m)}: "
              f"{a} % {m} = {a % m}, {b} % {m} = {b % m}")

    section("figure")
    t = residues_trace(-15, 19, 5)
    print(f"{len(t['frames'])} frames; C++ remainders differing from Python's in -15..19:",
          [x for x in range(-15, 20) if trunc_mod(x, 5) != x % 5])

    section("negative")
    a, b, m = 3, 10, 6
    print(f"({a} - {b}) % {m} = {(a - b) % m} in Python; C++'s remainder {trunc_mod(a - b, m)}, "
          f"plus {m}: {trunc_mod(a - b, m) + m}")

    section("survives")
    x, y, m = 123456789123456789, 987654321987654321, 10 ** 9 + 7
    print(f"(x + y) % m = {(x + y) % m}, (x % m + y % m) % m = {(x % m + y % m) % m}")
    print(f"(x - y) % m = {(x - y) % m}, (x % m - y % m) % m = {(x % m - y % m) % m}")
    print(f"(x * y) % m = {(x * y) % m}, (x % m) * (y % m) % m = {(x % m) * (y % m) % m}")
    c = [3, 0, -5, 7, 2]
    print(f"poly_mod({c}, x, m) = {poly_mod(c, x, m)}, exact % m = "
          f"{(3 * x ** 4 - 5 * x ** 2 + 7 * x + 2) % m}")

    section("does not survive")
    print(f"division: 6 % 10 == 16 % 10: {6 % 10 == 16 % 10}; 6 // 2 = {6 // 2}, "
          f"16 // 2 = {16 // 2}, congruent mod 10: {congruent(3, 8, 10)}, mod 5: {congruent(3, 8, 5)}")
    print(f"exponent: 3 % 7 == 10 % 7: {3 % 7 == 10 % 7}; 2**3 % 7 = {2 ** 3 % 7}, "
          f"2**10 % 7 = {2 ** 10 % 7}")
    u, v = 10 ** 9 + 8, 5
    print(f"comparison: max({u}, {v}) = {max(u, v)}, its residue {max(u, v) % MOD}; "
          f"max of the residues {max(u % MOD, v % MOD)}")
    print(f"floor division: 17 // 2 % 5 = {17 // 2 % 5}, (17 % 5) // 2 = {(17 % 5) // 2}")

    section("divisors of the modulus")
    big = 10 ** 20 + 13
    print(f"x = 10**20 + 13: x % 210 = {big % 210}; for d in 2, 3, 5, 6, 7, 10: "
          f"{[(d, big % d, big % 210 % d) for d in (2, 3, 5, 6, 7, 10)]}")

    section("decimal strings")
    s = "".join(str(i) for i in range(1, 2001))
    print(f"len(s) = {len(s)}, decimal_mod(s, MOD) = {decimal_mod(s, MOD)}")
    try:
        int(s)
    except ValueError as err:
        print("int(s):", err)
    old = sys.get_int_max_str_digits()
    sys.set_int_max_str_digits(0)
    print("with the limit lifted, int(s) % MOD =", int(s) % MOD)
    sys.set_int_max_str_digits(old)
    print(f"decimal_mod(s, 9) = {decimal_mod(s, 9)}, digit sum % 9 = {sum(map(int, s)) % 9}")

    section("counting")
    nums, k = [3, -8, 6, -1, 2, 4, -5], 4
    prefix, total = [0], 0
    for v in nums:
        total += v
        prefix.append(total)
    print(f"nums = {nums}, k = {k}")
    print(f"prefix sums {prefix}, mod {k}: {[p % k for p in prefix]}")
    print(f"count_subarrays_divisible = {count_subarrays_divisible(nums, k)}, "
          f"brute force = {brute_subarrays(nums, k)}")
    print(f"the subarrays: {divisible_subarrays(nums, k)}")
    print(f"count_pairs_divisible({nums}, 5) = {count_pairs_divisible(nums, 5)}, brute force = "
          f"{sum((nums[i] + nums[j]) % 5 == 0 for i in range(len(nums)) for j in range(i + 1, len(nums)))}")

    section("10**9 + 7")
    for p in (10 ** 9 + 7, 10 ** 9 + 9, 998244353):
        print(f"{p}: prime {is_prime(p)}, 2(p-1) = {2 * (p - 1)} <= 2**31 - 1: "
              f"{2 * (p - 1) <= 2 ** 31 - 1}, (p-1)**2 = {(p - 1) ** 2} <= 2**63 - 1: "
              f"{(p - 1) ** 2 <= 2 ** 63 - 1}")
    print(f"2**31 - 1 = {2 ** 31 - 1}, 2**63 - 1 = {2 ** 63 - 1}, "
          f"largest m with (m-1)**2 <= 2**63 - 1: {math.isqrt(2 ** 63 - 1) + 1}")
    print(f"legendre(65, 2) = {legendre(65, 2)}, legendre(66, 2) = {legendre(66, 2)}")
    print(f"65! % 2**64 = {math.factorial(65) % 2 ** 64}, 66! % 2**64 = {math.factorial(66) % 2 ** 64}")
    print(f"n! % 2**64 == 0 first at n = {next(n for n in range(1, 100) if math.factorial(n) % 2 ** 64 == 0)}")
    print(f"factorial_mod(10**6, MOD) = {factorial_mod(10 ** 6, MOD)}")
    print(f"prod_mod over 2..12 mod 13 = {prod_mod(range(2, 13), 13)}, mod 12 = {prod_mod(range(2, 12), 12)}")

    if "--time" in argv:
        section(f"timings, one run ({platform.machine()}, Python {sys.version.split()[0]})")
        for n in (10 ** 4, 10 ** 5):
            r1, s1 = once(exact_product, n)
            r2, s2 = once(factorial_mod, n, MOD)
            print(f"n = {n}: exact loop {s1:.3f} s, then % MOD; reduced loop {s2 * 1e3:.1f} ms; "
                  f"same: {r1 % MOD == r2}")
        _, s = once(math.factorial, 10 ** 5)
        print(f"math.factorial(10**5): {s:.3f} s")
        _, s = once(decimal_mod, s_ := "".join(str(i) for i in range(1, 2001)), MOD)
        print(f"decimal_mod of the {len(s_)}-digit string: {s * 1e3:.2f} ms")

    section("exercises")
    print("1.", [x for x in (38, -22, 98, -53) if congruent(x, 8, 15)])
    print("2.", 2 ** 100 % 7, 2 ** 3 % 7)
    print("3.", decimal_mod("123456789", 9), sum(range(1, 10)) % 9)
    print("4.", 2 * (MOD - 1), 3 * (MOD - 1), 2 ** 31 - 1)
    e5 = [2, -3, 5, -7, 1]
    print("5.", count_subarrays_divisible(e5, 3), brute_subarrays(e5, 3),
          [sum(e5[:i]) for i in range(len(e5) + 1)], divisible_subarrays(e5, 3))
    print("6.", [(a, b, c) for c in range(1, 12) for a in range(12) for b in range(a + 1, 12)
                 if congruent(a * c, b * c, 12)][:3], congruent(1, 4, 12 // math.gcd(4, 12)))


if __name__ == "__main__":
    main(sys.argv[1:])
