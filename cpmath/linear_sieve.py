"""Lesson 6: the linear sieve.

Every composite m is written exactly once, as m = i * p with p = lp(m), its
smallest prime factor, and i = m // p. The same pass computes any
multiplicative function, because it knows, for each m it writes, whether
the p it multiplies by is new to m or the smallest prime of i again.
"""


def linear_sieve(n):
    """(lp, primes) for n >= 0: lp[m] is the smallest prime factor of m
    for 2 <= m <= n (lp[0] = lp[1] = 0), primes the primes up to n.

    Invariant: when the outer loop is at i, every lp[m] with m <= i is
    final. The inner loop writes lp[i * p] = p for the primes p up to
    lp[i], so each composite is written once, by i = m // lp[m]."""
    lp = [0] * (n + 1)
    primes = []
    for i in range(2, n + 1):
        if lp[i] == 0:
            lp[i] = i
            primes.append(i)
        for p in primes:
            if p > lp[i] or i * p > n:
                break
            lp[i * p] = p
    return lp, primes


def linear_sieve_counts(n):
    """(writes, tests, largest): how many times linear_sieve(n) writes an
    entry of lp, how many primes its inner loop looks at in all (writes
    plus the ones that stop the loop), and the largest product i * p it
    computes (0 if none)."""
    lp = [0] * (n + 1)
    primes = []
    writes = tests = largest = 0
    for i in range(2, n + 1):
        if lp[i] == 0:
            lp[i] = i
            primes.append(i)
        for p in primes:
            tests += 1
            if p > lp[i]:
                break
            largest = max(largest, i * p)
            if i * p > n:
                break
            lp[i * p] = p
            writes += 1
    return writes, tests, largest


def multiplicative(n, f_pk):
    """f[0..n] for the multiplicative function f with f(p**e) = f_pk(p, e)
    (f[0] = 0, f[1] = 1 for n >= 1).

    pk[m] is the largest power of lp(m) that divides m, so m = pk[m] * r
    with r = m // pk[m] coprime to it, and f(m) = f(pk[m]) * f(r)."""
    f = [0] * (n + 1)
    lp = [0] * (n + 1)
    pk = [0] * (n + 1)
    e = [0] * (n + 1)
    primes = []
    if n >= 1:
        f[1] = 1
    for i in range(2, n + 1):
        if lp[i] == 0:
            lp[i] = pk[i] = i
            e[i] = 1
            f[i] = f_pk(i, 1)
            primes.append(i)
        for p in primes:
            m = i * p
            if p > lp[i] or m > n:
                break
            lp[m] = p
            if p < lp[i]:                 # p does not divide i
                pk[m], e[m] = p, 1
                f[m] = f[i] * f[p]
            else:                         # p = lp(i): one more factor p
                pk[m], e[m] = pk[i] * p, e[i] + 1
                f[m] = f[i // pk[i]] * f_pk(p, e[m])
    return f


def divisor_counts(n):
    """d(m), the number of divisors of m, for 0 <= m <= n (d[0] = 0)."""
    return multiplicative(n, lambda p, e: e + 1)


def divisor_sums(n):
    """sigma(m), the sum of the divisors of m, for 0 <= m <= n."""
    return multiplicative(n, lambda p, e: (p ** (e + 1) - 1) // (p - 1))


def mobius_sieve(n):
    """mu(m) for 0 <= m <= n (mu[0] = 0): 0 if a square above 1 divides m,
    else (-1) to the number of prime factors of m."""
    mu = [0] * (n + 1)
    lp = [0] * (n + 1)
    primes = []
    if n >= 1:
        mu[1] = 1
    for i in range(2, n + 1):
        if lp[i] == 0:
            lp[i] = i
            mu[i] = -1
            primes.append(i)
        for p in primes:
            if p > lp[i] or i * p > n:
                break
            lp[i * p] = p
            mu[i * p] = 0 if p == lp[i] else -mu[i]
    return mu


def phi_sieve(n):
    """phi(m), the count of 1 <= k <= m with gcd(k, m) = 1, for
    0 <= m <= n (phi[0] = 0)."""
    phi = [0] * (n + 1)
    lp = [0] * (n + 1)
    primes = []
    if n >= 1:
        phi[1] = 1
    for i in range(2, n + 1):
        if lp[i] == 0:
            lp[i] = i
            phi[i] = i - 1
            primes.append(i)
        for p in primes:
            if p > lp[i] or i * p > n:
                break
            lp[i * p] = p
            phi[i * p] = phi[i] * p if p == lp[i] else phi[i] * (p - 1)
    return phi


def omega_sieve(n):
    """omega(m), the number of distinct prime factors of m, for
    0 <= m <= n (omega[0] = omega[1] = 0)."""
    omega = [0] * (n + 1)
    lp = [0] * (n + 1)
    primes = []
    for i in range(2, n + 1):
        if lp[i] == 0:
            lp[i] = i
            omega[i] = 1
            primes.append(i)
        for p in primes:
            if p > lp[i] or i * p > n:
                break
            lp[i * p] = p
            omega[i * p] = omega[i] if p == lp[i] else omega[i] + 1
    return omega
