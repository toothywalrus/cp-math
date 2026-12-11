"""Print every number and output that lesson 14 shows.

    python3 -m cpmath.lesson14            # a few seconds
    python3 -m cpmath.lesson14 --time     # also the timings (about 30 s more)
"""
import math
import platform
import sys
import time

from cpmath.inverse import inverse
from cpmath.linear_sieve import phi_sieve
from cpmath.totient import euler_inverse, phi, pow_mod_euler, reduce_exponent, totient_sieve, tower_mod
from cpmath.totient_trace import sieve_trace
from cpmath.trial_division import factorize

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


def main(argv):
    print(sys.version.split()[0])

    section("opening")
    print(f"3**(4**5) has {len(str(3 ** 4 ** 5))} digits; pow(2, 3**(4**5), 10**6) = {pow(2, 3 ** 4 ** 5, 10 ** 6)}")
    print(f"tower_mod([2, 3, 4, 5], 10**6) = {tower_mod([2, 3, 4, 5], 10 ** 6)}")
    print(f"4**(5**6) has {math.floor(5 ** 6 * math.log10(4)) + 1} digits (5**6 * log10(4), rounded down, plus 1)")
    print(f"tower_mod([2, 3, 4, 5, 6], 10**6) = {tower_mod([2, 3, 4, 5, 6], 10 ** 6)}")

    section("definition")
    print(f"phi(1..12) = {[phi(n) for n in range(1, 13)]}")
    print(f"coprime to 12: {[k for k in range(1, 13) if math.gcd(k, 12) == 1]}")
    units = [k for k in range(20) if math.gcd(k, 20) == 1]
    print(f"coprime to 20: {units}")
    print(f"(k % 4, k % 5): {[(k % 4, k % 5) for k in units]}")
    print(f"phi(4) * phi(5) = {phi(4)} * {phi(5)} = {phi(4) * phi(5)}, phi(20) = {phi(20)}")
    print(f"not coprime: phi(4 * 6) = {phi(24)}, phi(4) * phi(6) = {phi(4) * phi(6)}")

    section("formula")
    for n in (36, 360, MOD, 10 ** 18 - 1):
        print(f"phi({n}) = {phi(n)}, factors {factorize(n)}")

    section("sieve")
    t = sieve_trace(30)
    print(f"figure: {len(t['frames'])} frames")
    print(f"totient_sieve(30)[1:] = {totient_sieve(30)[1:]}")
    print(f"totient_sieve(10**6) == phi_sieve(10**6): {totient_sieve(10 ** 6) == phi_sieve(10 ** 6)}")

    section("gauss")
    print(f"k/12 for k = 1..12 in lowest terms: "
          f"{[f'{k // math.gcd(k, 12)}/{12 // math.gcd(k, 12)}' for k in range(1, 13)]}")
    divs = [d for d in range(1, 13) if 12 % d == 0]
    print(f"divisors of 12: {divs}, phi: {[phi(d) for d in divs]}, sum {sum(phi(d) for d in divs)}")
    ph = totient_sieve(10 ** 6)
    print(f"reduced fractions a/b with 0 < a < b <= 8: {sum(ph[2:9])}; with b <= 10**6: {sum(ph[2:])}")

    section("euler")
    print(f"pow(a, phi(20), 20) for a coprime to 20: {[pow(a, phi(20), 20) for a in units]}")
    print(f"euler_inverse(17, 60) = pow(17, {phi(60) - 1}, 60) = {euler_inverse(17, 60)}, inverse(17, 60) = {inverse(17, 60)}")

    section("exponents")
    print(f"pow(3, 10**18, MOD) = {pow(3, 10 ** 18, MOD)}, pow(3, 10**18 % (MOD - 1), MOD) = "
          f"{pow(3, 10 ** 18 % (MOD - 1), MOD)}; 10**18 % (MOD - 1) = {10 ** 18 % (MOD - 1)}")
    print(f"pow(7, 12, 7) = {pow(7, 12, 7)}, pow(7, 12 % 6, 7) = {pow(7, 12 % 6, 7)}")
    print(f"last digit of 2**100: pow(2, 100, 10) = {pow(2, 100, 10)}; pow(2, 100 % 4, 10) = "
          f"{pow(2, 100 % 4, 10)}; pow(2, 100 % 4 + 4, 10) = {pow(2, 100 % 4 + 4, 10)}")
    print(f"powers of 2 mod 10, n = 0..9: {[pow(2, n, 10) for n in range(10)]}")
    print(f"m = 8: pow(2, 1, 8) = {pow(2, 1, 8)}, pow(2, 1 % 4 + 4, 8) = {pow(2, 1 % 4 + 4, 8)}; "
          f"reduce_exponent(1, 4) = {reduce_exponent(1, 4)}, pow_mod_euler(2, 1, 8) = {pow_mod_euler(2, 1, 8)}")
    print(f"pow_mod_euler(6, 10**30 + 1, 360) = {pow_mod_euler(6, 10 ** 30 + 1, 360)}, "
          f"pow(6, 10**30 + 1, 360) = {pow(6, 10 ** 30 + 1, 360)}")

    section("towers")
    print(f"tower_mod([2] * 6, 10**6) = {tower_mod([2] * 6, 10 ** 6)}, pow(2, 2**65536, 10**6) = "
          f"{pow(2, 2 ** 65536, 10 ** 6)}")
    chain = [10 ** 6]
    while chain[-1] > 1:
        chain.append(phi(chain[-1]))
    print(f"m, phi(m), phi(phi(m)), ... from 10**6: {chain}")
    for bases in ([0, 0], [0, 0, 0], [1, 10 ** 100], [3, 3, 3, 3]):
        print(f"tower_mod({bases if len(str(bases)) < 30 else '[1, 10**100]'}, 10) = {tower_mod(bases, 10)}")

    section("C++ check")
    print(f"sum of phi(1..10**7) = {sum(totient_sieve(10 ** 7))}")
    print(f"phi(10**18 - 1) = {phi(10 ** 18 - 1)}")

    if "--time" in argv:
        section(f"timings, best of 3 ({platform.machine()}, Python {sys.version.split()[0]})")
        print(f"totient_sieve(10**6): {best_of(3, totient_sieve, 10 ** 6):.3f} s")
        print(f"phi_sieve(10**6) (lesson 6, linear): {best_of(3, phi_sieve, 10 ** 6):.3f} s")
        print(f"phi(k) for each k <= 10**5 (trial division): "
              f"{best_of(3, lambda: [phi(k) for k in range(1, 10 ** 5 + 1)]):.3f} s")
        print(f"phi(10**18 - 1): {best_of(3, phi, 10 ** 18 - 1) * 1e3:.1f} ms")
        print(f"tower_mod([2, 3, 4, 5, 6], 10**6): {best_of(3, tower_mod, [2, 3, 4, 5, 6], 10 ** 6) * 1e3:.2f} ms")

    section("exercises")
    print("1.", phi(360), factorize(360))
    print("2.", [n for n in range(1, 10 ** 4) if phi(n) % 2])
    print("3.", pow(2, 10 ** 10, 100), 10 ** 10 % 40, pow(2, 10 ** 10 % 40 + 40, 100), pow(2, 10 ** 10 % 40, 100))
    print("4.", [n for n in range(1, 1000) if phi(n) == 12])
    print("5.", tower_mod([3, 3, 3, 3], 10), 3 ** 27 % 4, pow(3, 3 ** 27, 10))


if __name__ == "__main__":
    main(sys.argv[1:])
