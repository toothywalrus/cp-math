"""Print every number and output that lesson 2 shows.

    python3 -m cpmath.lesson02            # about a second
    python3 -m cpmath.lesson02 --scan     # also the full float-sqrt scan (slow)
"""
import math
import math.integer
import sys
from fractions import Fraction

from cpmath.division import (ceil_div, count_congruent, count_multiples,
                             isqrt, isqrt_steps, trunc_div, trunc_mod)


def section(title):
    print(f"\n== {title}")


def first_bad_float_sqrt():
    """The smallest k >= 1 for which int(math.sqrt(k*k - 1)) != k - 1."""
    k = 1
    sqrt = math.sqrt
    while int(sqrt(k * k - 1)) == k - 1:
        k += 1
    return k


def main(argv):
    print(sys.version.split()[0])

    section("divmod 17 by 5")
    print("17 // 5 =", 17 // 5, " 17 % 5 =", 17 % 5, " check:", 3 * 5 + 2)

    section("Python // and % on every sign")
    for a, b in ((7, 3), (-7, 3), (7, -3), (-7, -3)):
        print(f"{a:>2} // {b:>2} = {a // b:>2}   {a:>2} % {b:>2} = {a % b:>2}   "
              f"trunc_div = {trunc_div(a, b):>2}   trunc_mod = {trunc_mod(a, b):>2}")
    print("divmod(-7, 3) ->", divmod(-7, 3))

    section("ceiling division")
    for a, b in ((7, 3), (-7, 3), (6, 3), (7, -3)):
        print(f"ceil_div({a}, {b}) = {ceil_div(a, b)}   (a + b - 1) // b = {(a + b - 1) // b}"
              f"   exact: {math.ceil(Fraction(a, b))}")

    section("floats go wrong")
    a, b = 10 ** 18 + 1, 2
    print(f"a = 10**18 + 1, b = 2: math.ceil(a / b) = {math.ceil(a / b)}, ceil_div(a, b) = {ceil_div(a, b)}")
    a = 10 ** 18 - 1
    print(f"int((10**18 - 1) / 1) = {int(a / 1)}, (10**18 - 1) // 1 = {a // 1}")
    print("2**53 =", 2 ** 53, " float(2**53 + 1) == 2**53:", float(2 ** 53 + 1) == 2 ** 53)
    print("int(-7 / 2) =", int(-7 / 2), " -7 // 2 =", -7 // 2, " trunc_div(-7, 2) =", trunc_div(-7, 2))

    section("nested floor")
    n = 1000
    print(f"{n} // 7 // 11 = {n // 7 // 11}, {n} // 77 = {n // 77}")
    print(f"-{n} // 7 // 11 = {-n // 7 // 11}, -{n} // 77 = {-n // 77}")

    section("counting multiples")
    print("multiples of 4 in [-9, 13]:", [x for x in range(-9, 14) if x % 4 == 0])
    print("13 // 4 =", 13 // 4, " (-9 - 1) // 4 =", (-9 - 1) // 4,
          " count =", count_multiples(-9, 13, 4))
    print("C++-style: trunc(13 / 4) - trunc(-10 / 4) =", trunc_div(13, 4), "-", f"({trunc_div(-10, 4)})",
          "=", trunc_div(13, 4) - trunc_div(-10, 4))
    print("multiples of 7 in [10**18, 2*10**18]:", count_multiples(10 ** 18, 2 * 10 ** 18, 7))
    print("x in [1, 100] with x % 7 == 3:", count_congruent(1, 100, 3, 7),
          [x for x in range(1, 101) if x % 7 == 3][:3], "...")
    n = 10 ** 18
    print("divisible by 6 or 10 in [1, 10**18]:",
          n // 6 + n // 10 - n // math.lcm(6, 10))

    section("integer square root")
    n = 10 ** 18 - 1
    print(f"int(math.sqrt(10**18 - 1)) = {int(math.sqrt(n))}, math.isqrt = {math.isqrt(n)}, "
          f"isqrt = {isqrt(n)}")
    k = 67108865
    n = k * k - 1
    print(f"k = {k}, n = k*k - 1 = {n}: int(math.sqrt(n)) = {int(math.sqrt(n))}, "
          f"math.isqrt(n) = {math.isqrt(n)}")
    print("n < 2**53:", n < 2 ** 53, " float(n) == n:", float(n) == n,
          " math.sqrt(n) =", repr(math.sqrt(n)))
    print("k - 1 = 2**26 + 0?", k - 1 == 2 ** 26)
    if "--scan" in argv:
        print("first k with int(math.sqrt(k*k - 1)) != k - 1:", first_bad_float_sqrt())
    else:
        print("(run with --scan for the full search; it printed 67108865)")
    print("isqrt_steps(10**18 - 1) =", isqrt_steps(10 ** 18 - 1))
    print("steps after the start: 10**18 - 1:", len(isqrt_steps(10 ** 18 - 1)) - 1,
          " 2**200:", len(isqrt_steps(2 ** 200)) - 1,
          " 3**2000:", len(isqrt_steps(3 ** 2000)) - 1)
    print("ceiling sqrt of 10**18 + 1:", 1 + math.isqrt(10 ** 18), " of 10**18:", 1 + math.isqrt(10 ** 18 - 1))
    print("math.isqrt is math.integer.isqrt:", math.isqrt is math.integer.isqrt)

    section("exercises")
    print("1.", 17 // -5, 17 % -5, -17 // 5, -17 % 5, " C++:", trunc_div(-17, 5), trunc_mod(-17, 5))
    print("2.", count_multiples(-100, 100, 7), count_congruent(-100, 100, 3, 7))
    print("3.", count_multiples(1, 10 ** 18, 6) + count_multiples(1, 10 ** 18, 10)
          - count_multiples(1, 10 ** 18, 30))
    lo, hi = 10 ** 17, 10 ** 18
    print("5.", math.isqrt(hi) - math.isqrt(lo - 1), " isqrt(10**17) =", math.isqrt(lo),
          " isqrt(10**17 - 1) =", math.isqrt(lo - 1))
    print("6. (a % b + b) % b on -7, 3 in C++ terms:", trunc_mod(trunc_mod(-7, 3) + 3, 3))


if __name__ == "__main__":
    main(sys.argv[1:])
