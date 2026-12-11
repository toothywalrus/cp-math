"""Lesson 18: factorials, inverse factorials and binomial coefficients mod a
prime.

Tables of k! and 1/k! mod p for k <= n < p, built with one modular power:
the factorials forward, the inverse of n! by Fermat's little theorem, and the
other inverses downward. Then n choose k, permutations and multinomial
coefficients mod p in O(1) multiplications each.
"""
from cpmath.power import pow_mod


def factorial_tables(n, p):
    """([0!, 1!, ..., n!], [1/0!, 1/1!, ..., 1/n!]) mod a prime p, for
    0 <= n < p. The factorials go forward; 1/n! is (n!)**(p-2) (lesson 13);
    then 1/(k-1)! = k * 1/k!, since (k-1)! * k = k!."""
    if not 0 <= n < p:
        raise ValueError(f"need 0 <= n < p, got n = {n}, p = {p}: n! is 0 mod p once n >= p")
    fact = [1] * (n + 1)
    for k in range(1, n + 1):
        fact[k] = fact[k - 1] * k % p
    inv_fact = [1] * (n + 1)
    inv_fact[n] = pow_mod(fact[n], p - 2, p)    # the only power
    for k in range(n, 0, -1):
        inv_fact[k - 1] = inv_fact[k] * k % p
    return fact, inv_fact


class Binomials:
    """n choose k, permutations and multinomials mod a prime p, for
    0 <= n <= N < p: O(N) to build, O(1) per query."""

    def __init__(self, N, p):
        self.p = p
        self.fact, self.inv_fact = factorial_tables(N, p)

    def C(self, n, k):
        """n choose k mod p, for 0 <= n <= N; 0 when k < 0 or k > n."""
        if k < 0 or k > n:
            return 0
        return self.fact[n] * self.inv_fact[k] % self.p * self.inv_fact[n - k] % self.p

    def P(self, n, k):
        """n! / (n - k)! mod p: ordered choices of k of n; 0 when k > n."""
        if k < 0 or k > n:
            return 0
        return self.fact[n] * self.inv_fact[n - k] % self.p

    def multinomial(self, counts):
        """(c1 + c2 + ...)! / (c1! c2! ...) mod p: the orderings of a multiset
        with these counts. The total must be at most N."""
        r = self.fact[sum(counts)]
        for c in counts:
            r = r * self.inv_fact[c] % self.p
        return r

    def inverse(self, k):
        """1/k mod p for 1 <= k <= N, from the tables: (k-1)! / k!."""
        return self.fact[k - 1] * self.inv_fact[k] % self.p
