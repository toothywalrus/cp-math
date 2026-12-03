"""Print every number and output that lesson 1 shows.

    python3 -m cpmath.lesson01
"""
import math
import math.integer
import sys
import warnings
from functools import reduce

from cpmath.gcd import (euclid_steps, ext_gcd, ext_gcd_rows, fib, gcd, lcm,
                        solve_linear)

PHI = (1 + 5 ** 0.5) / 2


def section(title):
    print(f"\n== {title}")


def show_steps(a, b):
    for big, small, q, r in euclid_steps(a, b):
        print(f"{big} = {q}*{small} + {r}")
    print(f"gcd({a}, {b}) = {gcd(a, b)}, {len(euclid_steps(a, b))} division steps")


def main():
    print(sys.version.split()[0])

    section("divisors")
    for n in (12, 18):
        print(n, [d for d in range(1, n + 1) if n % d == 0])

    section("Euclid on 1071, 462")
    show_steps(1071, 462)

    section("without abs: a, b = b, a % b on (12, -18)")
    a, b = 12, -18
    while b:
        a, b = b, a % b
    print("result:", a)

    section("figures")
    show_steps(75, 27)
    show_steps(34, 21)

    section("smallest a > b >= 1 needing n steps (search up to 1000)")
    best = {}
    for a in range(2, 1000):
        for b in range(1, a):
            n = len(euclid_steps(a, b))
            if n not in best:
                best[n] = (a, b)
    for n in sorted(best)[:10]:
        print(n, best[n], (fib(n + 2), fib(n + 1)))

    section("worst cases for fixed-width inputs")
    k = 1
    while fib(k + 1) < 2 ** 63:
        k += 1
    print(f"F({k}) = {fib(k)} < 2^63 = {2 ** 63} <= F({k + 1}) = {fib(k + 1)}")
    print("so a < 2^63 allows at most", k - 2, "steps;",
          "steps on (F(92), F(91)):", len(euclid_steps(fib(92), fib(91))))
    k = 1
    while fib(k + 1) <= 10 ** 18:
        k += 1
    print(f"largest F(k) <= 10^18: F({k}) = {fib(k)}; at most {k - 2} steps for a <= 10^18")
    print("phi^5 =", PHI ** 5)
    print("1 + log_phi(10^18) =", 1 + math.log(10 ** 18, PHI))
    print("5 * 18 digits =", 5 * 18)
    print("steps for a < b, e.g. (27, 75):", euclid_steps(27, 75)[0], len(euclid_steps(27, 75)))
    print("smaller first, (F(91), F(92)):", len(euclid_steps(fib(91), fib(92))), "steps")
    print("(F(92), F(91)) and (F(91), F(92)), the larger count:",
          max(len(euclid_steps(fib(92), fib(91))), len(euclid_steps(fib(91), fib(92)))))

    section("extended Euclid on 240, 46")
    for q, r, x, y in ext_gcd_rows(240, 46):
        print(f"q={q} r={r} x={x} y={y}  check {240 * x + 46 * y}")
    print("ext_gcd(240, 46) =", ext_gcd(240, 46))
    print("ext_gcd(1071, 462) =", ext_gcd(1071, 462))
    print("ext_gcd(-240, 46) =", ext_gcd(-240, 46), "ext_gcd(0, 0) =", ext_gcd(0, 0))

    section("lcm")
    print("lcm(4, 6) =", lcm(4, 6), " gcd*lcm =", gcd(4, 6) * lcm(4, 6))
    a, b = 3_000_000_000, 4_000_000_000
    g = gcd(a, b)
    print("gcd =", g, " a // g * b =", a // g * b, " a * b =", a * b, " 2^63 - 1 =", 2 ** 63 - 1)

    section("math.gcd / math.lcm")
    for expr in ("math.gcd(12, 18)", "math.gcd(-12, 18)", "math.gcd(0, -5)",
                 "math.gcd(0, 0)", "math.gcd()", "math.gcd(12, 18, 27)",
                 "math.lcm(-4, 6)", "math.lcm(0, 5)", "math.lcm()",
                 "math.lcm(4, 6, 10)"):
        print(f"{expr} -> {eval(expr)}")
    print("math.gcd is math.integer.gcd ->", math.gcd is math.integer.gcd,
          " math.lcm is math.integer.lcm ->", math.lcm is math.integer.lcm)
    print("type(math.gcd) ->", type(math.gcd).__name__)
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        math.gcd(4, 6), math.lcm(4, 6)
    print("math.gcd and math.lcm with warnings as errors: no warning")
    try:
        math.gcd(2.0, 4)
    except TypeError as e:
        print("math.gcd(2.0, 4) -> TypeError:", e)
    print("-7 % 3 ->", -7 % 3, " -7 // 3 ->", -7 // 3)
    print("reduce(math.gcd, [84, 126, 210]) ->", reduce(math.gcd, [84, 126, 210]),
          " math.gcd(*[84, 126, 210]) ->", math.gcd(*[84, 126, 210]))

    section("ax + by = c")
    print("solve_linear(6, 10, 100) =", solve_linear(6, 10, 100))
    print("solve_linear(6, 10, 7) =", solve_linear(6, 10, 7))
    x0, y0, dx, dy = solve_linear(6, 10, 100)
    print("nonnegative solutions:", [(x0 + k * dx, y0 - k * dy) for k in range(0, 10)
                                    if y0 - k * dy >= 0])

    section("exercises")
    print("1.", gcd(1517, 1073), len(euclid_steps(1517, 1073)), "steps",
          [(q, r) for _, _, q, r in euclid_steps(1517, 1073)])
    g, x, y = ext_gcd(1517, 1073)
    print("2.", (g, x, y), 1517 * x + 1073 * y)
    print("3.", next((a, b) for a in range(2, 1000) for b in range(1, a)
                     if len(euclid_steps(a, b)) == 12))
    x0, y0, dx, dy = solve_linear(14, 21, 700)
    sols = [(x0 + k * dx, y0 - k * dy) for k in range(0, 200) if y0 - k * dy >= 0]
    print("4.", solve_linear(14, 21, 700), len(sols), sols[0], sols[-1],
          solve_linear(14, 21, 701))
    print("5.", reduce(lcm, range(1, 21)))
    n = 1
    while reduce(lcm, range(1, n + 2)) < 2 ** 63:
        n += 1
    print("   largest n with lcm(1..n) < 2^63:", n, reduce(lcm, range(1, n + 1)),
          "next:", reduce(lcm, range(1, n + 2)))
    print("6.", all(gcd(2 ** m - 1, 2 ** n - 1) == 2 ** gcd(m, n) - 1
                    for m in range(1, 61) for n in range(1, 61)))


if __name__ == "__main__":
    main()
