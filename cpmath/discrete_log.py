"""Lesson 17: orders, primitive roots and discrete logarithms.

The order of a mod m (the smallest k >= 1 with a**k == 1), primitive roots
(elements whose order is phi(m)), and the smallest x >= 0 with
a**x == b (mod m) by baby-step giant-step, first for gcd(a, m) = 1 and then
for any a and m.
"""
from cpmath.division import isqrt
from cpmath.gcd import gcd
from cpmath.inverse import inverse
from cpmath.power import pow_mod
from cpmath.totient import phi
from cpmath.trial_division import factorize


def order_naive(a, m):
    """The order of a mod m by multiplying until the power is 1 again:
    None if gcd(a, m) > 1, since then no power of a is 1 mod m."""
    if gcd(a, m) != 1:
        return None
    x, k = a % m, 1
    while x != 1 % m:
        x = x * a % m
        k += 1
    return k


def order(a, m):
    """The smallest k >= 1 with a**k == 1 (mod m), for m >= 1; None if
    gcd(a, m) > 1. The order divides phi(m): start from k = phi(m) and, for
    each prime q of phi(m), divide k by q while a**(k/q) is still 1."""
    if gcd(a, m) != 1:
        return None
    k = phi(m)
    for q, _ in factorize(k):
        while k % q == 0 and pow_mod(a, k // q, m) == 1 % m:
            k //= q
    return k


def is_primitive_root(g, m):
    """True when g has order phi(m) mod m: gcd(g, m) = 1 and
    g**(phi(m)/q) != 1 for every prime q dividing phi(m)."""
    if gcd(g, m) != 1:
        return False
    ph = phi(m)
    return all(pow_mod(g, ph // q, m) != 1 % m for q, _ in factorize(ph))


def has_primitive_root(m):
    """True when m >= 1 is 1, 2, 4, p**k or 2 p**k for an odd prime p: the
    moduli that have a primitive root."""
    if m in (1, 2, 4):
        return True
    if m % 4 == 0:
        return False
    if m % 2 == 0:
        m //= 2
    f = factorize(m)
    return len(f) == 1 and f[0][0] != 2


def primitive_root(m):
    """The smallest g >= 1 with order phi(m) mod m, or None if m has no
    primitive root. Each candidate costs one power per prime of phi(m)."""
    if not has_primitive_root(m):
        return None
    ph = phi(m)
    qs = [q for q, _ in factorize(ph)]
    for g in range(1, max(m, 2)):
        if gcd(g, m) == 1 and all(pow_mod(g, ph // q, m) != 1 % m for q in qs):
            return g


def discrete_log_coprime(a, b, m):
    """The smallest x >= 0 with a**x == b (mod m), or None, for m >= 1 and
    gcd(a, m) = 1. Baby-step giant-step: with n * n >= m, every candidate is
    x = i*n + j with 0 <= i, j < n. Store a**j for each j (the smallest j
    for each value); then for i = 0, 1, ... look up b * a**(-n*i)."""
    n = isqrt(m - 1) + 1                # n * n >= m > the order of a
    baby = {}
    x = 1 % m
    for j in range(n):                  # baby steps: a**0, ..., a**(n-1)
        baby.setdefault(x, j)           # keep the first j if powers repeat
        x = x * a % m
    giant = inverse(pow_mod(a, n, m), m)    # a**(-n)
    y = b % m
    for i in range(n):                  # giant steps: b, b a**-n, b a**-2n, ...
        if y in baby:                   # b a**(-n i) == a**j: a**(n i + j) == b
            return i * n + baby[y]
        y = y * giant % m
    return None


def discrete_log(a, b, m):
    """The smallest x >= 0 with a**x == b (mod m), or None, for any a, b and
    m >= 1. While g = gcd(a, m) > 1: x = k (the number of factors g taken
    out so far) is checked directly; a larger x needs g | b, and then
    c a**y == b (mod m) is the same as c (a/g) a**(y-1) == b/g (mod m/g).
    Once gcd(a, m) = 1, c is invertible and baby-step giant-step finishes."""
    a, b = a % m, b % m
    k, c = 0, 1 % m                     # for x >= k: a**x == b iff c a**(x-k) == b (mod m)
    while True:
        g = gcd(a, m)
        if g == 1:
            break
        if c == b:                      # x = k works
            return k
        if b % g:                       # every x > k needs g | b
            return None
        b, m, k = b // g, m // g, k + 1
        c = c * (a // g) % m
        a %= m
    y = discrete_log_coprime(a, b * inverse(c, m), m)
    return None if y is None else k + y
