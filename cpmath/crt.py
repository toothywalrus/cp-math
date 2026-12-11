"""Lesson 16: the Chinese remainder theorem.

Combining x == a1 (mod m1) and x == a2 (mod m2) into one congruence mod
lcm(m1, m2), for coprime moduli or not, any number of congruences by
merging them one at a time, and the classical formula for pairwise coprime
moduli.
"""
from cpmath.congruence import solve_congruence
from cpmath.gcd import gcd
from cpmath.inverse import inverse


def crt_pair(a1, m1, a2, m2):
    """The x with x == a1 (mod m1) and x == a2 (mod m2), for m1, m2 >= 1:
    None if there are none, else (a, m) meaning exactly x == a (mod m), with
    m = lcm(m1, m2) and 0 <= a < m. Write x = a1 + m1 t; the second
    congruence becomes m1 t == a2 - a1 (mod m2), which lesson 15 solves."""
    sol = solve_congruence(m1, a2 - a1, m2)
    if sol is None:                     # gcd(m1, m2) does not divide a2 - a1
        return None
    t, step = sol                       # t is determined mod step = m2 / gcd
    m = m1 * step                       # = lcm(m1, m2)
    return (a1 + m1 * t) % m, m


def crt(residues, moduli):
    """The x with x == residues[i] (mod moduli[i]) for every i, merged one
    congruence at a time: None if there are none, else (a, lcm of the
    moduli) with 0 <= a < lcm. No congruences at all give (0, 1)."""
    a, m = 0, 1                         # every x satisfies x == 0 (mod 1)
    for ai, mi in zip(residues, moduli):
        merged = crt_pair(a, m, ai, mi)
        if merged is None:
            return None
        a, m = merged
    return a, m


def crt_coprime(residues, moduli):
    """The classical formula, for pairwise coprime moduli: with M the product
    and M_i = M / m_i, x = sum of a_i * M_i * (M_i^-1 mod m_i), mod M. Term i
    is a_i mod m_i and 0 mod every other m_j."""
    M = 1
    for mi in moduli:
        M *= mi
    x = 0
    for ai, mi in zip(residues, moduli):
        Mi = M // mi
        x += ai * Mi * inverse(Mi, mi)
    return x % M, M


def crt_consistent(residues, moduli):
    """True exactly when the system has a solution: every pair agrees modulo
    the gcd of its two moduli."""
    k = len(moduli)
    return all((residues[i] - residues[j]) % gcd(moduli[i], moduli[j]) == 0
               for i in range(k) for j in range(i + 1, k))
