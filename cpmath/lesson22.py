"""Print every number and output that lesson 22 shows.

    python3 -m cpmath.lesson22            # a few seconds
    python3 -m cpmath.lesson22 --time     # also the timings
"""
import math
import platform
import random
import sys
import time

from cpmath.linear_sieve import mobius_sieve
from cpmath.mobius import (coprime_pairs, coprime_pairs_in, invert_divisor_sums, mobius, pairs_by_gcd,
                           pairs_divisible, pairs_with_gcd, primitive_words, sum_over_divisors)
from cpmath.mobius_trace import mobius_trace
from cpmath.totient import phi
from cpmath.trial_division import divisors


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
    print(f"pairs (a, b) with 1 <= a, b <= 6 and gcd 1: {coprime_pairs(6, 6)} of 36; counted: "
          f"{sum(math.gcd(a, b) == 1 for a in range(1, 7) for b in range(1, 7))}")
    print(f"coprime_pairs(10**6, 10**6) = {coprime_pairs(10 ** 6, 10 ** 6)}")

    section("the function")
    print(f"mu(1..16) = {[mobius(n) for n in range(1, 17)]}")
    print(f"mobius(30) = {mobius(30)}, mobius(60) = {mobius(60)}, mobius(1) = {mobius(1)}")
    print(f"divisors of 12: {divisors(12)}, mu: {[mobius(d) for d in divisors(12)]}, "
          f"sum {sum(mobius(d) for d in divisors(12))}")

    section("coprime pairs")
    print("N = 6: " + " ".join(f"{'+' if mobius(d) > 0 else '-'} {6 // d}^2" for d in range(1, 7) if mobius(d))
          + f" = {coprime_pairs(6, 6)}")
    for e in (1, 2, 3, 6):
        N = 10 ** e
        c = coprime_pairs(N, N)
        print(f"N = {N}: {c} coprime pairs, share {c / N ** 2:.6f}")
    print(f"6 / pi^2 = {6 / math.pi ** 2:.6f}")
    print(f"pairs_with_gcd(100, 100, g), g = 1..6: {[pairs_with_gcd(100, 100, g) for g in range(1, 7)]}")
    print(f"sum over g = 1..100: {sum(pairs_with_gcd(100, 100, g) for g in range(1, 101))}")
    s = sum(g * pairs_with_gcd(100, 100, g) for g in range(1, 101))
    print(f"sum of gcd(a, b) over 1 <= a, b <= 100: {s}; counted: "
          f"{sum(math.gcd(a, b) for a in range(1, 101) for b in range(1, 101))}")

    section("inversion")
    t = mobius_trace(20)
    print(f"mobius_trace(20): {len(t['frames'])} frames, f = {t['f']}")
    print(f"phi(12) = " + " ".join(f"{'+' if mobius(12 // d) > 0 else '-'} {d}" for d in divisors(12)[::-1]
                                   if mobius(12 // d)) + f" = {phi(12)}")
    g = list(range(21))
    print(f"invert_divisor_sums([0, 1, ..., 20])[1:] = {invert_divisor_sums(g)[1:]}")
    print(f"sum_over_divisors of that = {sum_over_divisors(invert_divisor_sums(g))[1:]}")

    section("arrays")
    v = [2, 3, 4, 6, 9, 12]
    G, F = pairs_divisible(v), pairs_by_gcd(v)
    print(f"values {v}")
    print(f"pairs_divisible: {({d: x for d, x in enumerate(G) if x})}")
    print(f"pairs_by_gcd: {({d: x for d, x in enumerate(F) if x})}")
    print(f"coprime_pairs_in = {coprime_pairs_in(v)} = {G[1]} - {G[2]} - {G[3]} + {G[6]}")
    print(f"sum of gcds over the pairs: {sum(d * x for d, x in enumerate(F))}")

    section("words")
    print(f"primitive_words(2, n), n = 1..12: {[primitive_words(2, n) for n in range(1, 13)]}")
    print(f"primitive_words(2, 6) = 2^6 - 2^3 - 2^2 + 2^1 = {2 ** 6 - 2 ** 3 - 2 ** 2 + 2}")
    print(f"primitive_words(26, 12) = {primitive_words(26, 12)} of {26 ** 12}")

    section("C++ check")
    print(f"coprime_pairs(50000, 50000) = {coprime_pairs(50000, 50000)}")

    if "--time" in argv:
        print(f"coprime_pairs(10**7, 10**7) = {coprime_pairs(10 ** 7, 10 ** 7)}")
        section(f"timings, best of 3 ({platform.machine()}, Python {sys.version.split()[0]})")
        s, _ = best_of_3(lambda: mobius_sieve(10 ** 6))
        print(f"mobius_sieve(10**6): {s:.3f} s")
        s, _ = best_of_3(lambda: coprime_pairs(10 ** 6, 10 ** 6))
        print(f"coprime_pairs(10**6, 10**6): {s:.3f} s")
        rng = random.Random(1)
        values = [rng.randint(1, 10 ** 5) for _ in range(10 ** 5)]
        s, c = best_of_3(lambda: coprime_pairs_in(values))
        print(f"coprime_pairs_in(10**5 values up to 10**5): {s:.3f} s, {c} of {10 ** 5 * (10 ** 5 - 1) // 2} pairs")
        s, F = best_of_3(lambda: pairs_by_gcd(values))
        print(f"pairs_by_gcd of the same: {s:.3f} s, {F[1]} with gcd 1")

    section("exercises")
    print("1.", [mobius(n) for n in (70, 84, 97, 2026)])
    print("2.", [(d, mobius(d), 100 // d) for d in range(1, 11) if mobius(d)],
          sum(mobius(d) * (100 // (d * d)) for d in range(1, 11)))
    print("3.", coprime_pairs(10, 15), pairs_with_gcd(20, 30, 2))
    print("4.", primitive_words(2, 12), [2 ** 12, 2 ** 6, 2 ** 4, 2 ** 2])


if __name__ == "__main__":
    main(sys.argv[1:])
