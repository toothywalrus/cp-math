"""Lesson 9: the number and sum of divisors.

From n = p1**e1 * ... * pk**ek, the divisors are the products
p1**f1 * ... * pk**fk with 0 <= fi <= ei. So d(n) = (e1 + 1)...(ek + 1),
sigma(n) is the product of the sums 1 + p + ... + p**e, and the divisors
can be listed one per choice of exponents. For every n up to a limit at
once, each i adds itself to its multiples: n/1 + n/2 + ... + n/n steps.
"""
from cpmath.sieve import primes_up_to


def num_divisors(factors):
    """d(n) from the factorization of n as a list of (p, e)."""
    count = 1
    for _, e in factors:
        count *= e + 1
    return count


def sum_divisors(factors):
    """sigma(n) from the factorization: the product over p**e of
    1 + p + ... + p**e = (p**(e + 1) - 1) // (p - 1)."""
    total = 1
    for p, e in factors:
        total *= (p ** (e + 1) - 1) // (p - 1)
    return total


def divisors_from_factors(factors):
    """All divisors of n, increasing, from its factorization: one for each
    choice of exponents 0 <= f <= e, built prime by prime."""
    divs = [1]
    for p, e in factors:
        divs = [d * p ** f for d in divs for f in range(e + 1)]
    return sorted(divs)


def divisor_count_sieve(n):
    """d(m) for 0 <= m <= n (d[0] = 0): every i adds 1 to each of its
    multiples, n // i of them."""
    d = [0] * (n + 1)
    for i in range(1, n + 1):
        for m in range(i, n + 1, i):
            d[m] += 1
    return d


def divisor_sum_sieve(n):
    """sigma(m) for 0 <= m <= n (sigma[0] = 0), the same way."""
    s = [0] * (n + 1)
    for i in range(1, n + 1):
        for m in range(i, n + 1, i):
            s[m] += i
    return s


def divisor_lists(n):
    """The divisors of every m <= n, each list increasing (divs[0] = [])."""
    divs = [[] for _ in range(n + 1)]
    for i in range(1, n + 1):
        for m in range(i, n + 1, i):
            divs[m].append(i)
    return divs


def harmonic_steps(n):
    """How many times the inner loops above run: n//1 + n//2 + ... + n//n,
    which is also d(1) + d(2) + ... + d(n)."""
    return sum(n // i for i in range(1, n + 1))


def max_divisors(limit):
    """(most, n): the largest d(n) for 1 <= n <= limit, and the smallest n
    that has it. Searches only n = 2**e1 * 3**e2 * 5**e3 * ... with
    e1 >= e2 >= e3 >= ...: moving the exponents of any n onto the smallest
    primes in decreasing order keeps d(n) and does not make n larger."""
    primes = primes_up_to(100)          # their product is far above 10**18
    best = (1, 1)

    def search(i, n, d, cap):
        nonlocal best
        if d > best[0] or (d == best[0] and n < best[1]):
            best = (d, n)
        p, e = primes[i], 0
        while e < cap and n * p <= limit:
            n *= p
            e += 1
            search(i + 1, n, d * (e + 1), e)

    search(0, 1, 1, 64)
    return best
