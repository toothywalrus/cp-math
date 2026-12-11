"""Print every number and output that lesson 15 shows.

    python3 -m cpmath.lesson15            # about a second
    python3 -m cpmath.lesson15 --time     # also the timings
"""
import math
import platform
import random
import sys
import time

from cpmath.congruence import (congruence_solutions, count_solutions_in_range, solve_congruence,
                               solve_congruence_bezout, step_cycles)
from cpmath.congruence_trace import congruence_trace
from cpmath.gcd import solve_linear


def section(title):
    print(f"\n== {title}")


def main(argv):
    print(sys.version.split()[0])

    section("opening")
    for a, b, m in ((7, 3, 26), (12, 18, 30), (12, 20, 30)):
        print(f"x in 0..{m - 1} with {a} x % {m} == {b}: {[x for x in range(m) if a * x % m == b]}")
    print(f"12 x % 30 for x in 0..9: {[12 * x % 30 for x in range(10)]}")

    section("solve")
    for a, b, m in ((12, 18, 30), (12, 20, 30), (7, 3, 26), (-12, 18, 30), (0, 0, 5), (0, 3, 5), (5, 3, 1)):
        print(f"solve_congruence({a}, {b}, {m}) = {solve_congruence(a, b, m)}")
    print(f"congruence_solutions(12, 18, 30) = {congruence_solutions(12, 18, 30)}")
    t = congruence_trace(12, 18, 30)
    print(f"figure: {len(t['frames'])} frames, solutions {t['solutions']}")

    section("structure")
    counts = {}
    for x in range(30):
        counts[12 * x % 30] = counts.get(12 * x % 30, 0) + 1
    print(f"how often each value of 12 x % 30 occurs for x in 0..29: {counts}")
    print(f"congruence_solutions(12, 0, 30) = {congruence_solutions(12, 0, 30)}")
    print(f"4 + each of them, mod 30: {sorted((4 + h) % 30 for h in congruence_solutions(12, 0, 30))}")

    section("python")
    for expr in ("pow(12, -1, 30)", "3 * pow(2, -1, 5) % 5", "congruence_solutions(2, 3, 30)"):
        try:
            print(f"{expr} = {eval(expr, {'congruence_solutions': congruence_solutions})}")
        except Exception as err:
            print(f"{expr} -> {type(err).__name__}: {err}")

    section("bezout")
    print(f"solve_linear(12, 30, 18) = {solve_linear(12, 30, 18)}")
    print(f"solve_congruence_bezout(12, 18, 30) = {solve_congruence_bezout(12, 18, 30)}")

    section("range")
    print(f"count_solutions_in_range(12, 18, 30, 1, 10**18) = {count_solutions_in_range(12, 18, 30, 1, 10 ** 18)}")
    print(f"count_solutions_in_range(12, 18, 30, 5, 28) = {count_solutions_in_range(12, 18, 30, 5, 28)}, "
          f"by search: {sum(1 for x in range(5, 29) if 12 * x % 30 == 18)}")
    x0, step = solve_congruence(12, 18, 30)
    lo = 10 ** 12 + 1
    first = lo + (x0 - lo) % step
    print(f"smallest solution >= {lo}: {first}, 12 * {first} % 30 = {12 * first % 30}")

    section("cycles")
    for a, m in ((4, 10), (15, 36), (7, 10)):
        cyc = step_cycles(a, m)
        print(f"step_cycles({a}, {m}): {len(cyc)} cycle{'s' if len(cyc) > 1 else ''} of {len(cyc[0])}: "
              f"{cyc if m <= 10 else cyc[0]}")
    print(f"visited from 0 by steps of 15 mod 36: {sorted(step_cycles(15, 36)[0])}")
    print(f"first t with 15 t % 36 == 21: solve_congruence(15, 21, 36) = {solve_congruence(15, 21, 36)}; "
          f"15 * 11 = {15 * 11} = {15 * 11 // 36} * 36 + {15 * 11 % 36}; "
          f"index of 21 in the cycle of 0: {step_cycles(15, 36)[0].index(21)}")

    section("C++ check")
    a, b, m = 600000000000000006, 999999999999999998, 10 ** 18
    print(f"solve_congruence({a}, {b}, 10**18) = {solve_congruence(a, b, m)}")

    if "--time" in argv:
        section(f"timings, best of 3 ({platform.machine()}, Python {sys.version.split()[0]})")
        rng = random.Random(15)
        cases = []
        for _ in range(10 ** 5):
            m = rng.randrange(2, 2 ** 60)
            g = rng.choice([1, 2, 6, 1000])
            cases.append((rng.randrange(m) * g, rng.randrange(m) * g, m))
        for name, f in (("solve_congruence", solve_congruence), ("solve_congruence_bezout", solve_congruence_bezout)):
            best = None
            for _ in range(3):
                t0 = time.perf_counter()
                for c in cases:
                    f(*c)
                s = time.perf_counter() - t0
                best = s if best is None else min(best, s)
            print(f"{name}, 10**5 random cases with m < 2**60: {best:.3f} s")

    section("exercises")
    print("1.", solve_congruence(15, 25, 35), congruence_solutions(15, 25, 35))
    print("2.", {b: len(congruence_solutions(6, b, 15)) for b in range(15)})
    print("3.", solve_congruence(14, 6, 22), count_solutions_in_range(14, 6, 22, 1, 1000))
    print("4.", sorted(step_cycles(15, 36)[0]), len(step_cycles(15, 36)[0]), math.gcd(15, 36))
    print("5.", all(all(solve_congruence(a, b, m) is not None for b in range(m)) == (math.gcd(a, m) == 1)
                    for m in range(1, 61) for a in range(m)))


if __name__ == "__main__":
    main(sys.argv[1:])
