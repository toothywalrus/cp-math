"""Lesson 10: prime powers in factorials.

Legendre's formula: the exponent of a prime p in n! is
n // p + n // p**2 + n // p**3 + ..., the count of multiples of p, plus
those of p**2, and so on. In base p it is (n - s_p(n)) / (p - 1), with
s_p the digit sum. From it: trailing zeros of n! in any base, whether m
divides n!, the smallest n with m | n!, and the power of p in a binomial
coefficient (Kummer: the carries when adding in base p).
"""
from cpmath.sieve import primes_up_to
from cpmath.trial_division import factorize


def legendre(n, p):
    """The exponent of the prime p in n! (n >= 0): n//p + n//p**2 + ...,
    computed as repeated division, so no power of p is ever formed."""
    e = 0
    while n:
        n //= p
        e += n
    return e


def digit_sum(n, b):
    """The sum of the digits of n >= 0 in base b >= 2."""
    s = 0
    while n:
        n, r = divmod(n, b)
        s += r
    return s


def legendre_digits(n, p):
    """The same exponent as (n - s_p(n)) / (p - 1)."""
    return (n - digit_sum(n, p)) // (p - 1)


def factorial_factorization(n):
    """n! as a list of (p, e), p increasing: every prime p <= n with its
    exponent from Legendre's formula."""
    return [(p, legendre(n, p)) for p in primes_up_to(n)]


def trailing_zeros(n, base=10):
    """The number of zeros at the end of n! written in base >= 2: the
    largest k with base**k | n!, the minimum over the prime powers q**f of
    the base of legendre(n, q) // f."""
    return min(legendre(n, q) // f for q, f in factorize(base))


def factorial_divisible(n, m):
    """True when m >= 1 divides n!: each prime power of m fits."""
    return all(legendre(n, p) >= e for p, e in factorize(m))


def smallest_factorial_multiple(m):
    """The smallest n >= 1 with m | n! (m >= 1). For each p**e of m, the
    smallest n with legendre(n, p) >= e is a multiple of p at most p*e;
    binary search over the multiples of p, then take the largest."""
    best = 1
    for p, e in factorize(m):
        lo, hi = 1, e                   # legendre(p * e, p) >= e
        while lo < hi:
            mid = (lo + hi) // 2
            if legendre(p * mid, p) >= e:
                hi = mid
            else:
                lo = mid + 1
        best = max(best, p * lo)
    return best


def binomial_exponent(n, k, p):
    """The exponent of p in C(n, k), 0 <= k <= n, by Legendre three
    times."""
    return legendre(n, p) - legendre(k, p) - legendre(n - k, p)


def carries(a, b, p):
    """How many carries adding a and b in base p produces."""
    count = carry = 0
    while a or b or carry:
        carry = 1 if a % p + b % p + carry >= p else 0
        count += carry
        a //= p
        b //= p
    return count
