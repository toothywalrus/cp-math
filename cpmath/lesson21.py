"""Print every number and output that lesson 21 shows.

    python3 -m cpmath.lesson21            # a few seconds
    python3 -m cpmath.lesson21 --time     # also the timings
"""
import math
import platform
import sys
import time
from itertools import permutations

from cpmath.inclusion_exclusion import (bounded_sums, count_coprime, count_divisible_by_any,
                                        derangement_table, derangements, signed_products, surjections)
from cpmath.inclusion_exclusion_trace import inclusion_exclusion_trace
from cpmath.totient import phi

MOD = 10 ** 9 + 7
PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]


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
    print(f"1..40: 20 even, 13 multiples of 3, 6 of both: 40 - 20 - 13 + 6 = {40 - 20 - 13 + 6}; "
          f"counted: {sum(1 for x in range(1, 41) if x % 2 and x % 3)}")

    section("figure")
    t = inclusion_exclusion_trace(40, [2, 3, 5])
    print(f"inclusion_exclusion_trace(40, [2, 3, 5]): {len(t['frames'])} frames, total {t['total']}")
    print(f"40 - 20 - 13 - 8 + 6 + 4 + 2 - 1 = {40 - 20 - 13 - 8 + 6 + 4 + 2 - 1}")
    print(f"left: {[x for x in range(1, 41) if math.gcd(x, 30) == 1]}")

    section("coprime in a range")
    print(f"signed_products([2, 3, 5]) = {signed_products([2, 3, 5])}")
    print(f"count_coprime(1, 40, 30) = {count_coprime(1, 40, 30)}")
    lo, hi, n = 10 ** 12, 2 * 10 ** 12, 360360
    print(f"count_coprime(10**12, 2 * 10**12, 360360) = {count_coprime(lo, hi, n)}")
    print(f"phi(360360) = {phi(n)}, count_coprime(1, 360360, 360360) = {count_coprime(1, n, n)}")
    prod = 1
    for i, p in enumerate(PRIMES + [53], 1):
        prod *= p
        if i in (9, 10, 15, 16):
            print(f"product of the first {i} primes: {prod}")
    big = math.prod(PRIMES)
    print(f"count_coprime(1, 10**18, {big}) = {count_coprime(1, 10 ** 18, big)}")

    section("divisible by any")
    print(f"count_divisible_by_any(100, [4, 6]) = {count_divisible_by_any(100, [4, 6])} = 25 + 16 - 8; "
          f"with 4 * 6 in place of lcm(4, 6): 25 + 16 - 4 = {25 + 16 - 4}")
    ds = [403004422, 241126990, 686489068, 595848758]
    print(f"count_divisible_by_any(10**18, {ds}) = {count_divisible_by_any(10 ** 18, ds)}")

    section("derangements")
    print(f"derangements(n), n = 0..10: {[derangements(n) for n in range(11)]}")
    ok = ["".join(map(str, p)) for p in permutations((1, 2, 3, 4)) if all(x != i for i, x in enumerate(p, 1))]
    print(f"of 1234: {ok}")
    print(f"4! - 4 * 3! + 6 * 2! - 4 * 1! + 1 * 0! = {24 - 4 * 6 + 6 * 2 - 4 + 1}")
    print(f"derangements(10) / 10! = {derangements(10) / math.factorial(10):.10f}, 1/e = {1 / math.e:.10f}")
    print(f"derangement_table(10, 1000) = {derangement_table(10, 1000)}")
    print(f"derangement_table(10**6, MOD)[10**6] = {derangement_table(10 ** 6, MOD)[10 ** 6]}")

    section("surjections")
    print(f"surjections(4, 2) = {surjections(4, 2)} = 2^4 - 2; surjections(5, 3) = {surjections(5, 3)} "
          f"= 3^5 - 3 * 2^5 + 3 * 1^5")
    print(f"surjections(10, k), k = 0..11: {[surjections(10, k) for k in range(12)]}")
    print(f"surjections(5, 3) / 3! = {surjections(5, 3) // 6}")

    section("bounded sums")
    print(f"bounded_sums(10, 3, 5) = {bounded_sums(10, 3, 5)} = {math.comb(12, 2)} - 3 * {math.comb(6, 2)}"
          f" (the next term needs 10 - 12 >= 0)")
    print(f"four dice with total 14: bounded_sums(10, 4, 5) = {bounded_sums(10, 4, 5)} of {6 ** 4}; counted: "
          f"{sum(1 for x in range(6 ** 4) if x % 6 + x // 6 % 6 + x // 36 % 6 + x // 216 == 10)}")

    if "--time" in argv:
        section(f"timings, best of 3 ({platform.machine()}, Python {sys.version.split()[0]})")
        s, _ = best_of_3(lambda: count_coprime(1, 10 ** 18, big))
        print(f"count_coprime(1, 10**18, product of 15 primes): {s:.3f} s")
        s, _ = best_of_3(lambda: derangement_table(10 ** 6, MOD))
        print(f"derangement_table(10**6, MOD): {s:.3f} s")

    section("exercises")
    print("1.", count_divisible_by_any(100, [4, 6]))
    print("2.", count_coprime(1, 1000, 210), [1000 // d if d > 0 else -(1000 // -d)
                                             for d in signed_products([2, 3, 5, 7])])
    print("3.", [math.comb(5, k) * derangements(5 - k) for k in range(6)])
    print("5.", bounded_sums(20, 4, 6), [math.comb(23, 3), math.comb(16, 3), math.comb(9, 3)])


if __name__ == "__main__":
    main(sys.argv[1:])
