"""Print every number and output that lesson 3 shows.

    python3 -m cpmath.lesson03
"""
import math
import random
import sys

from cpmath.gcd import euclid_steps
from cpmath.gcd_arrays import (count_subarrays_with_gcd, gcd_all,
                               gcd_without_each, prefix_gcds, shifted_gcd,
                               shortest_subarray_with_gcd_1,
                               subarray_gcd_counts, subarray_gcd_runs,
                               suffix_gcds)

PHI = (1 + 5 ** 0.5) / 2


def section(title):
    print(f"\n== {title}")


def fold_steps(a):
    """Total Euclid division steps of g = gcd(x, g) over a, starting at a[0]."""
    g, total = a[0], 0
    for x in a[1:]:
        total += len(euclid_steps(x, g))
        g = math.gcd(x, g)
    return total, g


def main():
    print(sys.version.split()[0])

    section("the gcd of a list")
    a = [84, 126, 210, 35, 50]
    print("a =", a, " prefix gcds:", prefix_gcds(a)[1:], " gcd_all:", gcd_all(a))

    section("cost of the fold")
    rng = random.Random(20261203)
    f = 2 ** 20 * 3 ** 10
    big = [f * rng.randint(1, 10 ** 6) for _ in range(100_000)]
    total, g = fold_steps(big)
    print(f"n = {len(big)} multiples of 2**20 * 3**10 below 10**18: gcd = {g}, "
          f"total division steps = {total}, bound 2(n-1) + log_phi(a[0]/g) = "
          f"{2 * (len(big) - 1) + math.log(big[0] / g, PHI):.1f}")
    fib = [0, 1]
    while len(fib) < 93:
        fib.append(fib[-1] + fib[-2])
    worst = fib[92:1:-1]
    total, g = fold_steps(worst)
    print(f"F(92), F(91), ..., F(2): {len(worst)} numbers, total steps = {total}, "
          f"bound = {2 * (len(worst) - 1) + math.log(worst[0] / g, PHI):.1f}")
    total, g = fold_steps(worst[:2])
    print(f"gcd(F(91), F(92)) alone: {total} steps")

    section("prefix and suffix gcds, the gcd without each element")
    a = [24, 36, 60, 9, 48]
    print("a =", a)
    print("pre =", prefix_gcds(a))
    print("suf =", suffix_gcds(a))
    w = gcd_without_each(a)
    print("without each:", w, " best:", max(w), "by removing a[%d] = %d" % (w.index(max(w)), a[w.index(max(w))]))

    section("shifted gcd")
    a = [5, 17, 29, 53]
    print("a =", a, " differences from a[0]:", [v - a[0] for v in a[1:]],
          " D =", math.gcd(*[v - a[0] for v in a[1:]]))
    for x in range(0, 8):
        print(f"x = {x}: gcd(a + x) = {shifted_gcd(a, x)}  check {math.gcd(*[v + x for v in a])}")

    section("runs of subarray gcds")
    a = [24, 36, 12, 8, 6, 9, 30]
    for r, runs in subarray_gcd_runs(a):
        print(f"r = {r}: {runs}")
    print("subarrays with gcd 3:", count_subarrays_with_gcd(a, 3))
    print("all counts:", dict(sorted(subarray_gcd_counts(a).items())))
    p = [2 ** i for i in range(21)]
    *_, (r, runs) = subarray_gcd_runs(p)
    print("[1, 2, 4, ..., 2**20]: runs at the end:", len(runs), " 1 + log2(2**20) =", 1 + 20)
    rng = random.Random(20261203)
    big = [rng.randint(1, 10 ** 9) for _ in range(100_000)]
    most = max(len(runs) for _, runs in subarray_gcd_runs(big))
    print(f"100000 random values up to 10**9: at most {most} runs at any r "
          f"(bound 1 + log2(10**9) = {1 + math.log2(10 ** 9):.1f})")

    section("shortest subarray with gcd 1")
    for a in ([6, 10, 15], [2, 6, 3, 4], [4, 6, 8], [6, 10, 15, 4]):
        print(a, "->", shortest_subarray_with_gcd_1(a))

    section("exercises")
    a = [18, 30, 42, 105, 70]
    w = gcd_without_each(a)
    print("1.", prefix_gcds(a), suffix_gcds(a), w, max(w), a[w.index(max(w))])
    a = [7, 19, 31, 55]
    print("2.", shifted_gcd(a, 5), math.gcd(*[v - a[0] for v in a[1:]]),
          sum(1 for x in range(1, 101) if shifted_gcd(a, x) > 1))
    a = [2, 4, 6, 3, 9, 27]
    print("3.", count_subarrays_with_gcd(a, 3))
    a = [1, 2, 4, 8, 16]
    *_, (r, runs) = subarray_gcd_runs(a)
    print("4.", runs)
    a = [100, 37, 64, 163]
    print("5.", math.gcd(*[v - a[0] for v in a[1:]]), [v % 9 for v in a])
    a = [6, 10, 15, 12, 20, 18]
    print("6.", shortest_subarray_with_gcd_1(a))


if __name__ == "__main__":
    main()
