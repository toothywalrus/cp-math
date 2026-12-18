"""Lesson 21: inclusion-exclusion.

Counting the elements that lie in none of several sets, by alternating sums
over the intersections: numbers coprime to n in a range, numbers divisible by
at least one of several divisors, derangements, surjections, and sums with
upper limits on the parts.
"""
from math import comb

from cpmath.gcd import lcm
from cpmath.trial_division import factorize


def signed_products(primes):
    """The products of all subsets of the given primes, each with the sign
    (-1)^(size of the subset); the empty product is 1. 2^len(primes) of them."""
    out = [1]
    for p in primes:
        out += [-d * p for d in out]        # the subsets that contain p as well
    return out


def count_coprime(lo, hi, n):
    """How many x in lo..hi have gcd(x, n) = 1, for n >= 1: a signed count of
    multiples for every product of different primes of n."""
    total = 0
    for d in signed_products([p for p, _ in factorize(n)]):
        multiples = hi // abs(d) - (lo - 1) // abs(d)
        total += multiples if d > 0 else -multiples
    return total


def count_divisible_by_any(N, ds):
    """How many x in 1..N are divisible by at least one of ds (all >= 1). A
    subset counts the multiples of its lcm; once the lcm passes N, the subset
    and everything that contains it count 0 and are skipped."""
    def walk(start, l):
        total = 0
        for i in range(start, len(ds)):
            m = lcm(l, ds[i])
            if m <= N:
                total += N // m - walk(i + 1, m)
        return total
    return walk(0, 1)


def derangements(n):
    """Permutations of n elements that leave no element in its place: the sum
    of (-1)^j C(n, j) (n - j)! over j."""
    total, term = 0, 1                      # term = n! / j!, from j = n down
    for j in range(n, -1, -1):
        total += -term if j % 2 else term
        term *= j
    return total


def derangement_table(n, m):
    """[D_0, ..., D_n] mod any m >= 1, by D_i = i D_{i-1} + (-1)^i."""
    d = [1 % m]
    for i in range(1, n + 1):
        d.append((i * d[-1] + (-1 if i % 2 else 1)) % m)
    return d


def surjections(n, k):
    """Functions from n elements onto all of k elements: the sum of
    (-1)^j C(k, j) (k - j)^n over j."""
    return sum((-1) ** j * comb(k, j) * (k - j) ** n for j in range(k + 1))


def bounded_sums(n, k, c):
    """Ways to write n as an ordered sum of k >= 1 integers, each in 0..c: the
    sum of (-1)^j C(k, j) C(n - j (c + 1) + k - 1, k - 1) over j."""
    total = 0
    for j in range(min(k, n // (c + 1)) + 1):
        ways = comb(k, j) * comb(n - j * (c + 1) + k - 1, k - 1)
        total += -ways if j % 2 else ways
    return total
