"""Lesson 7: the smallest-prime-factor sieve.

Store spf[m], the smallest prime factor of each m up to n. Then any m up to
n factors by dividing by spf[m] until 1 is left: one table lookup and one
division per prime factor counted with multiplicity, at most log2(m).
"""
from array import array
from math import isqrt

from cpmath.sieve import primes_up_to


def spf_sieve(n):
    """spf[m] = the smallest prime factor of m for 2 <= m <= n, as a list
    (spf[0] = 0, spf[1] = 1). The sieve of Eratosthenes, recording the
    first prime that crosses each number out."""
    spf = list(range(n + 1))
    p = 2
    while p * p <= n:
        if spf[p] == p:
            for m in range(p * p, n + 1, p):
                if spf[m] == m:
                    spf[m] = p
        p += 1
    return spf


def spf_table(n):
    """spf_sieve(n) as an array of 4-byte unsigned ints, filled by slice
    assignments: the primes p <= sqrt(n), largest first, each write p over
    all their multiples from p*p on, so the smallest one writes last."""
    spf = array("I", range(n + 1))
    for p in reversed(primes_up_to(isqrt(n))):
        spf[p * p::p] = array("I", [p]) * len(range(p * p, n + 1, p))
    return spf


def factorize_spf(x, spf):
    """The factorization of x as a list of (p, e), p increasing, for
    1 <= x < len(spf): divide by spf[x] until x is 1. That is one division
    per prime factor counted with multiplicity, at most log2(x)."""
    factors = []
    while x > 1:
        p = spf[x]
        x //= p
        if factors and factors[-1][0] == p:
            factors[-1] = (p, factors[-1][1] + 1)
        else:
            factors.append((p, 1))
    return factors


def distinct_primes_spf(x, spf):
    """The distinct prime factors of 1 <= x < len(spf), increasing."""
    primes = []
    while x > 1:
        p = spf[x]
        primes.append(p)
        while x % p == 0:
            x //= p
    return primes


def count_divisors_spf(x, spf):
    """d(x), the number of divisors, from the factorization."""
    count = 1
    for _, e in factorize_spf(x, spf):
        count *= e + 1
    return count
