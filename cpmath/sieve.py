"""Lesson 5: the sieve of Eratosthenes.

Write down 2..n, and for each prime p with p*p <= n cross out its multiples
from p*p on. What is never crossed out is prime. The plain version below is
the proof's loop; the bytearray version does the same crossings with one
slice assignment per prime, which is what makes it fast in Python.
"""
from itertools import compress
from math import isqrt


def sieve(n):
    """is_prime[0..n] as a list of bools (n >= 0): the sieve of
    Eratosthenes, crossing out the multiples of each prime p from p*p."""
    is_prime = [i >= 2 for i in range(n + 1)]
    p = 2
    while p * p <= n:
        if is_prime[p]:
            for m in range(p * p, n + 1, p):
                is_prime[m] = False
        p += 1
    return is_prime


def sieve_flags(n):
    """The same table as a bytearray of 0s and 1s (n >= 0). Each prime's
    multiples are cleared by one slice assignment, which runs in C."""
    flags = bytearray([1]) * (n + 1)
    flags[:2] = bytes(min(2, n + 1))
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            flags[p * p::p] = bytes(len(range(p * p, n + 1, p)))
    return flags


def primes_up_to(n):
    """All primes p <= n, increasing."""
    return list(compress(range(n + 1), sieve_flags(n)))


def count_primes(n):
    """pi(n), the number of primes p <= n."""
    return sieve_flags(n).count(1)


def crossings(n, start="square"):
    """How many times the sieve sets an entry to 0, counting entries that
    were 0 already. start="square": each prime p <= sqrt(n) from p*p, as
    sieve() does. start="double": each prime p <= n // 2 from 2*p, the
    version that does not use the p*p shortcut."""
    if start == "square":
        return sum(len(range(p * p, n + 1, p)) for p in primes_up_to(isqrt(n)))
    if start == "double":
        return sum(len(range(2 * p, n + 1, p)) for p in primes_up_to(n // 2))
    raise ValueError(start)
