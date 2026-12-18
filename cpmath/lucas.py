"""Lesson 20: Lucas's theorem.

n choose k mod a prime p for n far beyond p, from the base-p digits of n and
k: the product of the digits' own binomial coefficients, each below p and so
within lesson 18's tables. With the Chinese remainder theorem (lesson 16) the
same works mod any squarefree m.
"""
from cpmath.binomial import Binomials
from cpmath.crt import crt
from cpmath.power import pow_mod
from cpmath.trial_division import factorize


def base_digits(n, p):
    """The digits of n >= 0 in base p >= 2, lowest first; [0] for 0."""
    digits = [n % p]
    n //= p
    while n:
        digits.append(n % p)
        n //= p
    return digits


class Lucas:
    """n choose k mod a prime p, for any n >= 0: O(p) to build, then one
    table lookup per base-p digit of k."""

    def __init__(self, p):
        self.p = p
        self.small = Binomials(p - 1, p)        # every digit is at most p - 1

    def C(self, n, k):
        if k < 0 or k > n:
            return 0
        r = 1
        while k:                                # once k is 0, C(digit, 0) = 1
            r = r * self.small.C(n % self.p, k % self.p) % self.p
            if r == 0:
                return 0                        # a digit of k above n's digit
            n //= self.p
            k //= self.p
        return r


def binomial_falling(n, k, p):
    """C(n, k) mod a prime p for 0 <= n < p with no tables: n (n-1) ...
    (n-k+1) / k!, in O(min(k, n - k)) multiplications and one power."""
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    num = den = 1
    for i in range(k):
        num = num * (n - i) % p
        den = den * (i + 1) % p
    return num * pow_mod(den, p - 2, p) % p


def binomial_lucas(n, k, p):
    """C(n, k) mod a prime p with no tables, for a p too large for them:
    about k mod p steps for each digit, so fast when k's digits are small."""
    if k < 0 or k > n:
        return 0
    r = 1
    while k and r:
        r = r * binomial_falling(n % p, k % p, p) % p
        n //= p
        k //= p
    return r


def binomial_squarefree(n, k, m):
    """C(n, k) mod a squarefree m >= 1: Lucas mod each prime of m, combined
    by the Chinese remainder theorem."""
    factors = factorize(m)
    if any(e > 1 for _, e in factors):
        raise ValueError(f"{m} is not squarefree")
    primes = [p for p, _ in factors]
    return crt([Lucas(p).C(n, k) for p in primes], primes)[0]


def nonzero_in_row(n, p):
    """How many k in 0..n have C(n, k) not divisible by the prime p: digit i
    of k can be anything from 0 to digit i of n."""
    count = 1
    for d in base_digits(n, p):
        count *= d + 1
    return count
