"""Print every number and output that lesson 13 shows.

    python3 -m cpmath.lesson13            # a few seconds
    python3 -m cpmath.lesson13 --time     # also the timings (about 20 s more)
"""
import math
import platform
import random
import sys
import time
from fractions import Fraction

from cpmath.inverse import batch_inverses, div_mod, inverse, inverse_fermat, inverses_upto
from cpmath.inverse_trace import euclid_trace, table_trace

MOD = 10 ** 9 + 7


def section(title):
    print(f"\n== {title}")


def best_of(k, f, *args):
    best = None
    for _ in range(k):
        t0 = time.perf_counter()
        f(*args)
        s = time.perf_counter() - t0
        best = s if best is None else min(best, s)
    return best


def attempt(expr, env):
    try:
        return f"{expr} = {eval(expr, env)}"
    except Exception as err:
        return f"{expr} -> {type(err).__name__}: {err}"


def main(argv):
    print(sys.version.split()[0])
    env = {"inverse": inverse, "inverse_fermat": inverse_fermat, "MOD": MOD, "p": MOD}

    section("opening")
    print(f"inverse(2, MOD) = {inverse(2, MOD)}, 2 * {inverse(2, MOD)} % MOD = {2 * inverse(2, MOD) % MOD}")
    print(f"inverse(3, MOD) = {inverse(3, MOD)}, 1/2 + 1/3 = {(inverse(2, MOD) + inverse(3, MOD)) % MOD}, "
          f"5/6 = {div_mod(5, 6, MOD)}")
    h = sum(Fraction(1, i) for i in range(1, 101))
    print(f"H(100) = P/Q with Q of {len(str(h.denominator))} digits; P * Q^-1 % MOD = "
          f"{h.numerator * inverse(h.denominator, MOD) % MOD}; "
          f"sum of inverse(i, MOD) for i <= 100: {sum(inverse(i, MOD) for i in range(1, 101)) % MOD}")

    section("existence")
    print(f"inverse(17, 60) = {inverse(17, 60)}, 17 * 53 = {17 * 53} = {17 * 53 // 60} * 60 + {17 * 53 % 60}")
    print(attempt("inverse(18, 60)", env))
    print(f"invertible mod 12: {[(a, inverse(a, 12)) for a in range(12) if math.gcd(a, 12) == 1]}")
    print(f"18 * x % 60 for x in 0..9: {[18 * x % 60 for x in range(10)]}")
    t = euclid_trace(17, 60)
    print(f"figure: euclid_trace(17, 60): gcd {t['gcd']}, inverse {t['inverse']}, {len(t['frames'])} frames")

    section("fermat")
    print(f"5 * i % 13 for i = 1..12: {[5 * i % 13 for i in range(1, 13)]}")
    print(f"pow(a, 12, 13) for a = 1..12: {[pow(a, 12, 13) for a in range(1, 13)]}")
    print(f"inverse_fermat(17, MOD) = {inverse_fermat(17, MOD)}, inverse(17, MOD) = {inverse(17, MOD)}")
    print(f"mod 10: pow(3, 10 - 2, 10) = {pow(3, 8, 10)}, 3 * {pow(3, 8, 10)} % 10 = {3 * pow(3, 8, 10) % 10}; "
          f"inverse(3, 10) = {inverse(3, 10)}")
    print(f"341 = 11 * 31: pow(2, 340, 341) = {pow(2, 340, 341)}, pow(3, 340, 341) = {pow(3, 340, 341)}")

    section("python")
    for expr in ("pow(17, -1, 60)", "pow(18, -1, 60)", "pow(0, p - 2, p)", "pow(0, -1, p)",
                 "pow(5, -1, 1)", "inverse(5, 1)", "pow(-17, -1, 60)", "pow(17, -1, -60)"):
        print(attempt(expr, env))

    section("table")
    tt = table_trace(12, 13)
    print(f"inverses_upto(12, 13) = {inverses_upto(12, 13)}")
    print(f"figure: {len(tt['frames'])} frames")
    inv = inverses_upto(10 ** 6, MOD)
    print(f"inverses_upto(10**6, MOD): all i * inv[i] % MOD == 1: "
          f"{all(i * inv[i] % MOD == 1 for i in range(1, 10 ** 6 + 1))}")
    print(attempt("inverses_upto(13, 13)", {"inverses_upto": inverses_upto}))
    print(f"mod 15: inverse(4, 15) = {inverse(4, 15)}, 15 = {15 // 4} * 4 + {15 % 4}, "
          f"gcd(3, 15) = {math.gcd(3, 15)}")

    section("batch")
    rng = random.Random(13)
    xs = [rng.randrange(1, MOD) for _ in range(6)]
    print(f"xs = {xs}")
    print(f"batch_inverses = {batch_inverses(xs, MOD)}")
    print(f"same as inverse each: {batch_inverses(xs, MOD) == [inverse(x, MOD) for x in xs]}")

    if "--time" in argv:
        section(f"timings, best of 3 ({platform.machine()}, Python {sys.version.split()[0]})")
        rng = random.Random(1)
        xs = [rng.randrange(1, MOD) for _ in range(10 ** 5)]
        for name, f in (("inverse (extended Euclid)", lambda: [inverse(x, MOD) for x in xs]),
                        ("inverse_fermat (pow_mod)", lambda: [inverse_fermat(x, MOD) for x in xs]),
                        ("pow(x, MOD - 2, MOD)", lambda: [pow(x, MOD - 2, MOD) for x in xs]),
                        ("pow(x, -1, MOD)", lambda: [pow(x, -1, MOD) for x in xs]),
                        ("batch_inverses", lambda: batch_inverses(xs, MOD))):
            print(f"{name}, 10**5 random x: {best_of(3, f):.3f} s")
        n = 10 ** 6
        print(f"inverses_upto(10**6, MOD): {best_of(3, inverses_upto, n, MOD):.3f} s")
        print(f"pow(i, -1, MOD) for i <= 10**6: {best_of(3, lambda: [pow(i, -1, MOD) for i in range(1, n + 1)]):.3f} s")
        print(f"batch_inverses(1..10**6): {best_of(3, batch_inverses, range(1, n + 1), MOD):.3f} s")

    section("exercises")
    print("1.", inverse(23, 100), 23 * inverse(23, 100))
    print("2.", [(a, inverse(a, 12)) for a in range(12) if math.gcd(a, 12) == 1])
    print("3.", inverse(7, 26), div_mod(3, 7, 26), 7 * div_mod(3, 7, 26))
    print("4.", [(a, pow(a, 8, 10), inverse(a, 10)) for a in range(10) if math.gcd(a, 10) == 1])
    print("5.", {q: [a for a in range(1, q) if a * a % q == 1] for q in (13, 97, 101, 7919)})


if __name__ == "__main__":
    main(sys.argv[1:])
