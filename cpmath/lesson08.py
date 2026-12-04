"""Print every number and output that lesson 8 shows.

    python3 -m cpmath.lesson08            # a few seconds
    python3 -m cpmath.lesson08 --time     # also the timings (about 20 s more)
"""
import platform
import sys
import time
from math import isqrt, log

from cpmath.segmented import (count_primes_segmented, first_multiple, primes_in_range,
                              segment, segment_flags, segment_writes)
from cpmath.segmented_trace import segmented_trace
from cpmath.sieve import count_primes, primes_up_to


def section(title):
    print(f"\n== {title}")


def once(f, *args):
    t0 = time.perf_counter()
    r = f(*args)
    return r, time.perf_counter() - t0


def segment_without_max(lo, hi):
    """segment(), with each prime starting at the first multiple at or
    after lo, even below p*p (the bug of exercise 2)."""
    is_prime = [m >= 2 for m in range(lo, hi + 1)]
    for p in primes_up_to(isqrt(hi)):
        for m in range((lo + p - 1) // p * p, hi + 1, p):
            is_prime[m - lo] = False
    return is_prime


def main(argv):
    print(sys.version.split()[0])

    section("opening")
    lo, hi = 10 ** 12, 10 ** 12 + 10 ** 6
    ps = primes_in_range(lo, hi)
    print(f"primes_in_range(10**12, 10**12 + 10**6): {len(ps)} primes, "
          f"first {ps[:3]}, last {ps[-1]}")
    print(f"base primes: {len(primes_up_to(isqrt(hi)))} (up to isqrt(hi) = {isqrt(hi)})")

    section("figure")
    t = segmented_trace(100, 159)
    print(f"window 100..159: base {t['base']}, {t['writes']} writes, {t['composites']} composites, "
          f"{len(t['primes'])} primes {t['primes']}, {len(t['frames'])} frames")
    print("first_multiple(p, 100) for the base primes:",
          {p: first_multiple(p, 100) for p in t["base"]})

    section("small windows")
    for lo, hi in ((0, 30), (1, 1), (2, 2), (90, 96), (10 ** 9, 10 ** 9 + 100),
                   (2 ** 31 - 101, 2 ** 31 - 1)):
        print(f"primes_in_range({lo}, {hi}) = {primes_in_range(lo, hi)}")

    section("cost")
    print(f"{'window':>26} {'base primes':>11} {'writes':>8} {'idle':>7} {'primes':>6}"
          f" {'width/ln(hi)':>12}")
    for e in (9, 12, 14):
        lo, hi = 10 ** e, 10 ** e + 10 ** 6
        w, idle = segment_writes(lo, hi)
        nb = len(primes_up_to(isqrt(hi)))
        np_ = segment_flags(lo, hi).count(1)
        print(f"[10^{e}, 10^{e} + 10^6]".rjust(26)
              + f" {nb:>11} {w:>8} {idle:>7} {np_:>6} {10 ** 6 / log(hi):>12.0f}")

    section("blocks")
    print("count_primes_segmented(10**8) =", count_primes_segmented(10 ** 8))
    n, block = 10 ** 9, 1 << 20
    windows = len(range(0, n + 1, block))
    base = primes_up_to(isqrt(n))
    slices = sum(sum(1 for p in base if p * p <= min(lo + block - 1, n))
                 for lo in range(0, n + 1, block))
    print(f"n = 10**9, block = 2**20: {windows} windows, {len(base)} base primes, "
          f"{slices} slice assignments")
    print("windows for n = 10**8, block = 2**16:", len(range(0, 10 ** 8 + 1, 1 << 16)),
          " for n = 10**9, block = 2**12:", len(range(0, 10 ** 9 + 1, 1 << 12)))

    if "--time" in argv:
        section(f"timings, one run ({platform.machine()}, Python {sys.version.split()[0]})")
        for e in (9, 12, 14):
            _, s = once(primes_in_range, 10 ** e, 10 ** e + 10 ** 6)
            print(f"primes_in_range(10**{e}, 10**{e} + 10**6): {s:.3f} s")
        c, s = once(count_primes, 10 ** 8)
        print(f"count_primes(10**8) (lesson 5, one bytearray): {c}  {s:.2f} s")
        for k in (16, 18, 20, 22, 24):
            c, s = once(count_primes_segmented, 10 ** 8, 1 << k)
            print(f"count_primes_segmented(10**8, 2**{k}): {c}  {s:.2f} s")
        c, s = once(count_primes_segmented, 10 ** 9)
        print(f"count_primes_segmented(10**9): {c}  {s:.2f} s")

    section("exercises")
    t = segmented_trace(100, 159)
    three = [m for m, ps in t["frames"][-1]["labels"].items() if len(ps.split()) == 3]
    print("1.", three, "crossed by 11:", sorted(int(m) for m, ps in t["frames"][-1]["labels"].items()
                                            if "11" in ps.split()))
    bad = segment_without_max(2, 30)
    print("2.", [m for m in range(2, 31) if bad[m - 2]], "against",
          [m for m in range(2, 31) if segment(2, 30)[m - 2]])
    base100 = primes_up_to(100)
    print("3.", segment_flags(10000, 10200, base100) == segment_flags(10000, 10200),
          segment_flags(10000, 10201, base100)[-1], segment_flags(10000, 10201)[-1])
    print("4.", segment_writes(10 ** 14, 10 ** 14 + 10 ** 6))
    print("5.", windows, slices)


if __name__ == "__main__":
    main(sys.argv[1:])
