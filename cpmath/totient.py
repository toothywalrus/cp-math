"""Lesson 14: Euler's totient and Euler's theorem.

phi(n) from the factorization, phi of every number up to n by a sieve, the
inverse and the reduction of exponents that Euler's theorem allows, and
power towers mod m.
"""
from cpmath.gcd import gcd
from cpmath.power import pow_mod
from cpmath.trial_division import factorize


def phi(n):
    """Euler's phi(n) for n >= 1: how many k in 1..n have gcd(k, n) = 1.
    phi(n) = n (1 - 1/p1) (1 - 1/p2) ... over the distinct primes of n; each
    step takes the multiples of p out of what is left, and divides exactly."""
    result = n
    for p, _ in factorize(n):
        result -= result // p           # result * (1 - 1/p)
    return result


def totient_sieve(n):
    """[phi(0), phi(1), ..., phi(n)] with phi(0) = 0, in O(n log log n).
    Start from phi[m] = m. A p whose entry is still p has no smaller prime
    factor, so it is prime, and every multiple of p gets the factor 1 - 1/p."""
    phi = list(range(n + 1))
    for p in range(2, n + 1):
        if phi[p] == p:                 # untouched so far: p is prime
            for m in range(p, n + 1, p):
                phi[m] -= phi[m] // p
    return phi


def euler_inverse(a, m):
    """The inverse of a mod m as a**(phi(m) - 1), for gcd(a, m) = 1: by
    Euler's theorem a * a**(phi(m) - 1) = a**phi(m) == 1. Needs phi(m), so
    the factorization of m; lesson 13's inverse (extended Euclid) does not."""
    if gcd(a, m) != 1:
        raise ValueError(f"{a} has no inverse mod {m}")
    return pow_mod(a, phi(m) - 1, m)


def reduce_exponent(n, ph):
    """An exponent that gives the same power as n mod m, for every base,
    where ph = phi(m): n itself if n < ph, else n % ph + ph."""
    return n if n < ph else n % ph + ph


def pow_mod_euler(a, n, m):
    """a**n mod m with the exponent first reduced by reduce_exponent. Correct
    for every a, coprime to m or not (the + phi(m) is what makes it so)."""
    return pow_mod(a, reduce_exponent(n, phi(m)), m)


def capped_power(a, s, cap):
    """a**s if that is below cap, else None, for a >= 0. s = None stands for
    an exponent known only to be >= cap (then 0**s = 0 and 1**s = 1)."""
    if a <= 1:
        return 1 if s == 0 else a       # 0**0 = 1, as in Python
    if s is None:
        return None                     # a**s >= 2**cap > cap
    v = 1
    for _ in range(s):                  # at most log2(cap) rounds before v >= cap
        v *= a
        if v >= cap:
            return None
    return v


def tower_mod(bases, m):
    """bases[0] ** bases[1] ** ... ** bases[-1] mod m, the powers taken from
    the top down as usual, for bases >= 0 and m >= 1, without building the
    tower. Each level knows its exponent exactly while that is below cap;
    above cap, the exponent is reduced mod phi of the level's modulus, plus
    phi (Euler's theorem with n >= log2 m). The recursion depth is
    len(bases)."""
    cap = max(64, m.bit_length())

    def level(i, m):
        # (the tower from bases[i] up if it is below cap, else None; it mod m)
        a = bases[i]
        if i == len(bases) - 1:
            return (a if a < cap else None), a % m
        ph = phi(m)
        exact, r = level(i + 1, ph)
        e = exact if exact is not None else r + ph
        return capped_power(a, exact, cap), pow_mod(a, e, m)

    return level(0, m)[1]
