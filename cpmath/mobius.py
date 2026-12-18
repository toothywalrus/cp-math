"""Lesson 22: the Moebius function and Moebius inversion.

mu(d) is inclusion-exclusion's sign for the divisor d. Counting coprime pairs
in a grid and in an array, undoing a sum over divisors or over multiples, and
counting words that are not a repetition of a shorter one.
"""
from cpmath.linear_sieve import mobius_sieve
from cpmath.trial_division import divisors, factorize


def mobius(n):
    """mu(n) for n >= 1: 0 if a square above 1 divides n, else (-1) to the
    number of primes of n."""
    factors = factorize(n)
    if any(e > 1 for _, e in factors):
        return 0
    return -1 if len(factors) % 2 else 1


def coprime_pairs(N, M):
    """How many (a, b) with 1 <= a <= N and 1 <= b <= M have gcd(a, b) = 1:
    the sum of mu(d) * (N // d) * (M // d) over d."""
    n = min(N, M)
    mu = mobius_sieve(n)
    return sum(mu[d] * (N // d) * (M // d) for d in range(1, n + 1) if mu[d])


def pairs_with_gcd(N, M, g):
    """The same with gcd(a, b) = g >= 1: divide both numbers by g."""
    return coprime_pairs(N // g, M // g)


def sum_over_divisors(f):
    """g with g[n] = the sum of f[d] over the divisors d of n, for
    1 <= n < len(f). Index 0 is not used."""
    g = [0] * len(f)
    for d in range(1, len(f)):
        for m in range(d, len(f), d):
            g[m] += f[d]
    return g


def invert_divisor_sums(g):
    """The f that sum_over_divisors turns into g, without mu: when the loop
    reaches d, f[d] is final, and it is taken out of every larger multiple."""
    f = list(g)
    for d in range(1, len(f)):
        for m in range(2 * d, len(f), d):
            f[m] -= f[d]
    return f


def invert_multiple_sums(G):
    """The F with G[d] = the sum of F[m] over the multiples m of d below
    len(G): the same from the top down."""
    F = list(G)
    for d in range(len(F) - 1, 0, -1):
        for m in range(2 * d, len(F), d):
            F[d] -= F[m]
    return F


def pairs_divisible(values):
    """G with G[d] = how many pairs i < j have values[i] and values[j] both
    divisible by d, for 1 <= d <= max(values); values are >= 1."""
    top = max(values, default=0)
    count = [0] * (top + 1)
    for v in values:
        count[v] += 1
    G = [0] * (top + 1)
    for d in range(1, top + 1):
        c = sum(count[d::d])
        G[d] = c * (c - 1) // 2
    return G


def coprime_pairs_in(values):
    """How many pairs i < j have gcd(values[i], values[j]) = 1."""
    G = pairs_divisible(values)
    mu = mobius_sieve(len(G) - 1)
    return sum(m * g for m, g in zip(mu, G))


def pairs_by_gcd(values):
    """F with F[g] = how many pairs i < j have gcd exactly g."""
    return invert_multiple_sums(pairs_divisible(values))


def primitive_words(k, n):
    """Words of length n >= 1 over k letters that are not a shorter word
    repeated: the sum of mu(n // d) * k^d over the divisors d of n."""
    return sum(mobius(n // d) * k ** d for d in divisors(n))
