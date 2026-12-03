"""Lesson 4: primality and factoring by trial division.

Every composite n has a prime factor at most sqrt(n), so testing or
factoring n needs divisions only up to sqrt(n). The functions below are
the plain loop, the 6k +- 1 wheel, factorization, all divisors, and
factoring by a precomputed list of primes.
"""


def is_prime(n):
    """True when n is prime: trial division by 2, then by odd d with
    d*d <= n."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def is_prime_wheel(n):
    """is_prime, dividing only by 2, 3 and the numbers 6k - 1, 6k + 1:
    every prime above 3 has that form."""
    if n < 4:
        return n >= 2
    if n % 2 == 0 or n % 3 == 0:
        return False
    d = 5
    while d * d <= n:
        if n % d == 0 or n % (d + 2) == 0:
            return False
        d += 6
    return True


def smallest_prime_factor(n):
    """The smallest prime dividing n, for n >= 2."""
    if n % 2 == 0:
        return 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return d
        d += 2
    return n


def factorize(n):
    """The prime factorization of n >= 1 as a list of (p, e), p increasing.

    Invariant: when d is tried, n has no prime factor below d. So a d that
    divides n is prime, and once d*d > n what is left of n is 1 or prime.
    """
    factors = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            factors.append((d, e))
        d += 1 if d == 2 else 2
    if n > 1:
        factors.append((n, 1))
    return factors


def divisors(n):
    """All divisors of n >= 1, increasing. Each d <= sqrt(n) pairs with
    n // d >= sqrt(n), so the loop stops at sqrt(n)."""
    small, large = [], []
    d = 1
    while d * d <= n:
        if n % d == 0:
            small.append(d)
            if d * d != n:
                large.append(n // d)
        d += 1
    return small + large[::-1]


def primes_by_trial(limit):
    """All primes up to limit, each found by trial division by the primes
    already found (up to its square root). The sieve of the next lesson is
    much faster; this one takes well under a second up to 10**6."""
    primes = []
    for m in range(2, limit + 1):
        prime = True
        for p in primes:
            if p * p > m:
                break
            if m % p == 0:
                prime = False
                break
        if prime:
            primes.append(m)
    return primes


def factorize_with_primes(n, primes):
    """factorize(n), dividing only by primes: the list must hold every
    prime up to some P >= isqrt(n), in increasing order."""
    factors = []
    for p in primes:
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            factors.append((p, e))
    else:
        # every prime was tried, so n has no prime factor up to P = the
        # last one; that makes it 1 or prime only if P >= isqrt(n), i.e.
        # (P + 1)**2 > n
        last = primes[-1] if primes else 1
        if (last + 1) ** 2 <= n:
            raise ValueError("not enough primes for this n")
    if n > 1:
        factors.append((n, 1))
    return factors


def count_trial_divisions(n):
    """How many remainders n % d is_prime(n) computes (n >= 2)."""
    if n % 2 == 0:
        return 1
    count, d = 1, 3
    while d * d <= n:
        count += 1
        if n % d == 0:
            return count
        d += 2
    return count
