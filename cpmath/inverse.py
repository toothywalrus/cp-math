"""Lesson 13: modular inverses.

The inverse of a mod m by extended Euclid (any m, when gcd(a, m) = 1) and by
Fermat's little theorem (m prime), division mod m, the inverses of 1..n mod a
prime in linear time, and the inverses of any list with a single inversion.
"""
from cpmath.gcd import ext_gcd
from cpmath.power import pow_mod


def inverse(a, m):
    """The x in [0, m) with a * x == 1 (mod m), for m >= 1. From Bezout,
    a*x + m*y = gcd(a, m), so x exists exactly when the gcd is 1; otherwise
    ValueError. (Mod 1 every number is 0, and 0 is the inverse.)"""
    g, x, _ = ext_gcd(a % m, m)
    if g != 1:
        raise ValueError(f"{a} has no inverse mod {m}: gcd({a}, {m}) = {g}")
    return x % m


def inverse_fermat(a, p):
    """The inverse of a mod a prime p, for a not divisible by p: a**(p - 2),
    since a**(p - 1) == 1 (mod p) by Fermat's little theorem. The function
    cannot check that p is prime; for a composite p the result may be wrong."""
    if a % p == 0:
        raise ValueError(f"{a} is divisible by {p}: no inverse")
    return pow_mod(a, p - 2, p)


def div_mod(b, a, m):
    """b / a mod m: the x in [0, m) with a * x == b (mod m), when
    gcd(a, m) = 1."""
    return b * inverse(a, m) % m


def inverses_upto(n, p):
    """[0, 1/1, 1/2, ..., 1/n] mod a prime p > n, in O(n). Write p = q i + r
    with 0 < r < i; then q i + r == 0, so 1/i == -q / r (mod p), and r < i
    has its inverse already. (inv[0] = 0 is a placeholder.)"""
    if not 0 <= n < p:
        raise ValueError("need 0 <= n < p")
    inv = [0] * (n + 1)
    if n >= 1:
        inv[1] = 1 % p
    for i in range(2, n + 1):
        inv[i] = (p - p // i) * inv[p % i] % p
    return inv


def batch_inverses(xs, m):
    """The inverses of all of xs mod m with one call to inverse: with the
    prefix products P[k] = xs[0] * ... * xs[k-1], 1/xs[k] = P[k] / P[k+1].
    Each x must be coprime to m (else ValueError, from the one inversion)."""
    prefix = [1 % m]
    for x in xs:
        prefix.append(prefix[-1] * x % m)
    inv_all = inverse(prefix[-1], m)            # 1 / (xs[0] * ... * xs[n-1])
    out = [0] * len(xs)
    for k in range(len(xs) - 1, -1, -1):
        out[k] = inv_all * prefix[k] % m        # 1 / xs[k]
        inv_all = inv_all * xs[k] % m           # now 1 / P[k]
    return out
