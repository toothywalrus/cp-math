"""Factorials and inverse factorials mod a prime p, for the lesson 13 solvers:
the inverses of 1..n come from lesson 13's linear-time table, and
1/k! = 1/(k-1)! * 1/k."""
from cpmath.inverse import inverses_upto


def factorial_tables(n, p):
    fact = [1] * (n + 1)
    for k in range(1, n + 1):
        fact[k] = fact[k - 1] * k % p
    inv = inverses_upto(n, p)
    inv_fact = [1] * (n + 1)
    for k in range(1, n + 1):
        inv_fact[k] = inv_fact[k - 1] * inv[k] % p
    return fact, inv_fact
