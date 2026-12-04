"""Lesson 8: the segmented sieve.

The primes in a window lo..hi need only the primes up to sqrt(hi): each
composite in the window has its smallest prime factor among them. So sieve
those "base primes" once, then cross their multiples out of the window
alone. Memory is the window plus the base primes, wherever the window is.
"""
from itertools import compress
from math import isqrt

from cpmath.sieve import primes_up_to


def first_multiple(p, lo):
    """Where prime p starts crossing out in a window that begins at lo:
    the first multiple of p at or after lo, but never below p*p."""
    return max(p * p, (lo + p - 1) // p * p)


def segment(lo, hi):
    """is_prime for lo..hi as a list of bools, index m - lo, for
    0 <= lo <= hi. The plain loop: each base prime p <= sqrt(hi) crosses
    out its multiples in the window, from first_multiple(p, lo)."""
    is_prime = [m >= 2 for m in range(lo, hi + 1)]
    for p in primes_up_to(isqrt(hi)):
        for m in range(first_multiple(p, lo), hi + 1, p):
            is_prime[m - lo] = False
    return is_prime


def segment_flags(lo, hi, base=None):
    """The same as a bytearray of 0s and 1s, one slice assignment per base
    prime. base: the primes up to at least sqrt(hi), increasing; computed
    when not given."""
    flags = bytearray([1]) * (hi - lo + 1)
    for m in range(lo, min(2, hi + 1)):
        flags[m - lo] = 0
    if base is None:
        base = primes_up_to(isqrt(hi))
    for p in base:
        if p * p > hi:
            break
        start = first_multiple(p, lo)
        flags[start - lo::p] = bytes(len(range(start, hi + 1, p)))
    return flags


def primes_in_range(lo, hi):
    """All primes p with lo <= p <= hi, increasing."""
    return list(compress(range(lo, hi + 1), segment_flags(lo, hi)))


def count_primes_segmented(n, block=1 << 20):
    """pi(n) for n >= 0, sieving 0..n in windows of `block` numbers:
    memory for one window and the primes up to sqrt(n), not for n
    entries."""
    base = primes_up_to(isqrt(n))
    count = 0
    for lo in range(0, n + 1, block):
        count += segment_flags(lo, min(lo + block - 1, n), base).count(1)
    return count


def segment_writes(lo, hi):
    """How many times segment(lo, hi) sets an entry to False, counting
    entries that were False already, and how many base primes write
    nothing at all."""
    writes = idle = 0
    for p in primes_up_to(isqrt(hi)):
        k = len(range(first_multiple(p, lo), hi + 1, p))
        writes += k
        idle += k == 0
    return writes, idle
